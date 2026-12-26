/**
 * Auto-merge workflow script for report-only PRs.
 * Centralized, refactored, and aligned with modern JavaScript best practices.
 */

const fs = require('fs');
const yaml = require('js-yaml');
const { execSync, execFileSync } = require('child_process');

const ALLOWED_AUTHORS = ['aegisfleet'];

const prSrcPath = process.env.PR_SRC_PATH || '';
const getPath = (file) => prSrcPath ? `${prSrcPath}/${file}` : file;

/**
 * Validates the contents and structure of _data/categories.yml if it has changed.
 * @param {Array<string>} files List of changed files in the PR
 * @param {string} owner Repo owner
 * @param {string} repo Repo name
 * @param {number} prNumber PR number
 * @param {object} github GitHub Octokit client
 * @param {object} core GitHub Actions Core helper
 */
async function validateCategoriesYaml(files, owner, repo, prNumber, github, core) {
  if (!files.includes('_data/categories.yml')) {
    return;
  }

  core.info('Validating _data/categories.yml...');
  try {
    const content = fs.readFileSync(getPath('_data/categories.yml'), 'utf8');
    const parsed = yaml.load(content);
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
      throw new Error('YAML content is not a valid key-value mapping.');
    }
    // Validate all keys and values are strings
    for (const [key, value] of Object.entries(parsed)) {
      if (typeof key !== 'string' || typeof value !== 'string') {
        throw new Error(`Invalid entry under key "${key}": both key and value must be strings (e.g., "Category": "Emoji").`);
      }
    }
    core.info('  ✅ _data/categories.yml validation passed.');
  } catch (err) {
    const errorMsg = `❌ カテゴリ定義検証エラー: _data/categories.yml\n\nエラー詳細: ${err.message}`;
    core.error(errorMsg);
    await github.rest.issues.createComment({ 
      owner, 
      repo, 
      issue_number: prNumber, 
      body: `${errorMsg}\n\n自動マージを中止しました。_data/categories.yml を修正してください。`
    });
    throw new Error(`Validation failed for _data/categories.yml: ${err.message}`);
  }
}


/**
 * Validates the structure of _data/integrations.yml if it has changed.
 * The file is synced from the Muse connector catalog by
 * scripts/update_integrations.py; a malformed file would break badges
 * site-wide, so auto-merge requires the documented schema.
 */
function isMapping(value) {
  return Boolean(value) && typeof value === 'object' && !Array.isArray(value);
}

function validateIntegrationPlatforms(platforms) {
  if (!isMapping(platforms)) {
    throw new Error('"platforms" must be a mapping.');
  }
  for (const [platform, info] of Object.entries(platforms)) {
    if (!isMapping(info) || typeof info.label !== 'string' || !info.label) {
      throw new Error(`platform "${platform}" must have a string "label".`);
    }
  }
}

function validateIntegrationSupport(serviceId, support, platforms) {
  if (!isMapping(support)) {
    throw new Error(`service "${serviceId}" must have a "support" mapping.`);
  }
  for (const [platform, detail] of Object.entries(support)) {
    if (!(platform in platforms)) {
      throw new Error(`service "${serviceId}" references unknown platform "${platform}".`);
    }
    if (!isMapping(detail) || typeof detail.type !== 'string' || !detail.type) {
      throw new Error(`service "${serviceId}" support.${platform} must have a string "type".`);
    }
    if (detail.capabilities !== undefined && !isMapping(detail.capabilities)) {
      throw new Error(`service "${serviceId}" support.${platform}.capabilities must be a mapping.`);
    }
  }
}

function validateIntegrationService(serviceId, entry, platforms) {
  if (!isMapping(entry)) {
    throw new Error(`service "${serviceId}" must be a mapping.`);
  }
  if (typeof entry.name !== 'string' || !entry.name) {
    throw new Error(`service "${serviceId}" must have a string "name".`);
  }
  if (entry.report_slug !== null && typeof entry.report_slug !== 'string') {
    throw new Error(`service "${serviceId}" report_slug must be a string or null.`);
  }
  validateIntegrationSupport(serviceId, entry.support, platforms);
}

async function validateIntegrationsYaml(files, owner, repo, prNumber, github, core) {
  if (!files.includes('_data/integrations.yml')) {
    return;
  }

  core.info('Validating _data/integrations.yml...');
  try {
    const content = fs.readFileSync(getPath('_data/integrations.yml'), 'utf8');
    const parsed = yaml.load(content);
    if (!isMapping(parsed)) {
      throw new Error('YAML content is not a valid mapping.');
    }
    validateIntegrationPlatforms(parsed.platforms);
    if (!isMapping(parsed.services)) {
      throw new Error('"services" must be a mapping.');
    }
    for (const [serviceId, entry] of Object.entries(parsed.services)) {
      validateIntegrationService(serviceId, entry, parsed.platforms);
    }
    core.info('  ✅ _data/integrations.yml validation passed.');
  } catch (err) {
    const errorMsg = `❌ 対応状況データ検証エラー: _data/integrations.yml\n\nエラー詳細: ${err.message}`;
    core.error(errorMsg);
    await github.rest.issues.createComment({
      owner,
      repo,
      issue_number: prNumber,
      body: `${errorMsg}\n\n自動マージを中止しました。_data/integrations.yml を修正してください。`
    });
    throw new Error(`Validation failed for _data/integrations.yml: ${err.message}`);
  }
}

/**
 * Finds the end marker of frontmatter in the file content.
 * @param {string} content Markdown file content
 * @param {number} startOffset Offset to start searching from
 * @returns {{index: number, length: number}} The index and length of the closing marker
 */
function findFrontmatterEndMarker(content, startOffset) {
  const patterns = [
    { pattern: '\n---\n', length: 5 },
    { pattern: '\r\n---\r\n', length: 7 },
    { pattern: '\n---\r\n', length: 6 },
    { pattern: '\r\n---\n', length: 6 }
  ];
  for (const { pattern, length } of patterns) {
    const index = content.indexOf(pattern, startOffset);
    if (index !== -1) {
      return { index, length };
    }
  }
  return { index: -1, length: 0 };
}

/**
 * Validates frontmatter of all modified Markdown files.
 * @param {Array<string>} files List of changed files in the PR
 * @param {string} owner Repo owner
 * @param {string} repo Repo name
 * @param {number} prNumber PR number
 * @param {object} github GitHub Octokit client
 * @param {object} core GitHub Actions Core helper
 * @returns {Promise<boolean>} True if any YAML normalization is needed
 */
async function validateMarkdownFrontmatter(files, owner, repo, prNumber, github, core) {
  const mdFiles = files.filter(f => f.endsWith('.md'));
  let needsFix = false;

  for (const file of mdFiles) {
    core.info(`Validating frontmatter: ${file}`);
    let content;
    try {
      content = fs.readFileSync(getPath(file), 'utf8');
    } catch (err) {
      if (err.code === 'ENOENT') {
        core.info(`  File ${file} not found (possibly deleted) — skipping validation.`);
        continue;
      }
      throw err;
    }

    // Check frontmatter starts correctly
    if (!content.startsWith('---\n') && !content.startsWith('---\r\n')) {
      const errorMsg = `❌ フロントマター検証エラー: ${file}\n\nファイルが「---」で始まっていません。フロントマターの開始マーカーがありません。`;
      core.error(errorMsg);
      await github.rest.issues.createComment({ 
        owner, 
        repo, 
        issue_number: prNumber, 
        body: `${errorMsg}\n\n自動マージを中止しました。フロントマターを修正してください。`
      });
      throw new Error(`Frontmatter validation failed for ${file}: missing opening ---`);
    }

    const startMarkerLength = content.startsWith('---\r\n') ? 5 : 4;
    const { index: endMarkerIndex, length: lineEndingLength } = findFrontmatterEndMarker(content, startMarkerLength);

    if (endMarkerIndex === -1) {
      const errorMsg = `❌ フロントマター検証エラー: ${file}\n\nフロントマターの終了マーカー「---」が見つかりません。`;
      core.error(errorMsg);
      await github.rest.issues.createComment({ 
        owner, 
        repo, 
        issue_number: prNumber, 
        body: `${errorMsg}\n\n自動マージを中止しました。フロントマターを修正してください。`
      });
      throw new Error(`Frontmatter validation failed for ${file}: missing closing ---`);
    }

    if (endMarkerIndex === startMarkerLength) {
      const errorMsg = `❌ フロントマター検証エラー: ${file}\n\n空のフロントマターが検出されました（開始「---」の直後に終了「---」があります）。\nフロントマターの内容が本文に漏れ出している可能性があります。`;
      core.error(errorMsg);
      await github.rest.issues.createComment({ 
        owner, 
        repo, 
        issue_number: prNumber, 
        body: `${errorMsg}\n\n自動マージを中止しました。フロントマターを修正してください。`
      });
      throw new Error(`Frontmatter validation failed for ${file}: empty frontmatter detected`);
    }

    const frontmatterContent = content.substring(startMarkerLength, endMarkerIndex + 1);
    let parsed;
    try {
      parsed = yaml.load(frontmatterContent);
      core.info('  ✅ YAML syntax is valid.');

      const normalizedYaml = yaml.dump(parsed, {
        allowUnicode: true,
        sortKeys: false,
        lineWidth: -1
      });

      if (frontmatterContent.trim() !== normalizedYaml.trim()) {
        core.info('  ⚠️ YAML format is not normalized. Will run auto-fix.');
        needsFix = true;
      } else {
        core.info('  ✅ YAML format is normalized.');
      }
    } catch (yamlErr) {
      const errorMsg = `❌ フロントマター検証エラー: ${file}\n\nYAML構文エラー: ${yamlErr.message}`;
      core.error(errorMsg);
      await github.rest.issues.createComment({ 
        owner, 
        repo, 
        issue_number: prNumber, 
        body: `${errorMsg}\n\n自動マージを中止しました。フロントマターを修正してください。`
      });
      throw new Error(`Frontmatter validation failed for ${file}: ${yamlErr.message}`);
    }

    const isTrending = file.startsWith('_trending/');
    const requiredFields = isTrending ? ['title'] : ['title', 'tool_name'];
    const missingFields = requiredFields.filter(field => !parsed || !parsed[field]);
    if (missingFields.length > 0) {
      const errorMsg = `❌ フロントマター検証エラー: ${file}\n\n必須フィールドが見つかりません: ${missingFields.join(', ')}\n\nフロントマターの形式が正しくない可能性があります。`;
      core.error(errorMsg);
      await github.rest.issues.createComment({ 
        owner, 
        repo, 
        issue_number: prNumber, 
        body: `${errorMsg}\n\n自動マージを中止しました。フロントマターを修正してください。`
      });
      throw new Error(`Frontmatter validation failed for ${file}: missing required fields: ${missingFields.join(', ')}`);
    }
    core.info(`  ✅ Required fields present: ${requiredFields.join(', ')}`);

    const bodyContent = content.substring(endMarkerIndex + lineEndingLength);
    const hasDuplicate = bodyContent.includes('# === フロントマター ===') || 
                        (bodyContent.includes('title: "') && (isTrending || bodyContent.includes('tool_name: "')));

    if (hasDuplicate && !isTrending) {
      const errorMsg = `❌ フロントマター検証エラー: ${file}\n\n本文内にフロントマターの内容が重複して存在します。\nフロントマターが2回記述されている可能性があります。`;
      core.error(errorMsg);
      await github.rest.issues.createComment({ 
        owner, 
        repo, 
        issue_number: prNumber, 
        body: `${errorMsg}\n\n自動マージを中止しました。重複を削除してください。`
      });
      throw new Error(`Frontmatter validation failed for ${file}: duplicate frontmatter content in body`);
    }
    core.info('  ✅ No duplicate frontmatter detected.');
  }

  return needsFix;
}

/**
 * Validates Mermaid diagram syntax in modified Markdown files using static checks.
 * @param {Array<string>} files List of changed files in the PR
 * @param {string} owner Repo owner
 * @param {string} repo Repo name
 * @param {number} prNumber PR number
 * @param {object} github GitHub Octokit client
 * @param {object} core GitHub Actions Core helper
 */
async function validateMermaidSyntax(files, owner, repo, prNumber, github, core) {
  const mdFiles = files.filter(f => f.endsWith('.md') && fs.existsSync(getPath(f)));
  if (mdFiles.length === 0) {
    return;
  }

  core.info(`Validating Mermaid syntax in ${mdFiles.length} Markdown file(s)...`);
  const failedFiles = [];

  for (const file of mdFiles) {
    try {
      execFileSync('/usr/bin/python3', ['scripts/check_mermaid.py', '--static', getPath(file)], {
        encoding: 'utf8',
        stdio: ['ignore', 'pipe', 'pipe']
      });
      core.info(`  ✅ Mermaid syntax OK: ${file}`);
    } catch (err) {
      const detail = (err.stdout || err.stderr || err.message || '').trim();
      failedFiles.push({ file, detail });
    }
  }

  if (failedFiles.length > 0) {
    const detailsText = failedFiles
      .map(({ file, detail }) => `### ${file}
\`\`\`
${detail}
\`\`\``)
      .join('\n\n');
    const errorMsg = `❌ Mermaid構文検証エラー\n\n${detailsText}`;
    core.error(errorMsg);
    await github.rest.issues.createComment({
      owner,
      repo,
      issue_number: prNumber,
      body: `${errorMsg}\n\n自動マージを中止しました。Mermaid図の構文（括弧や記号を含むノードラベル・subgraph・エッジラベルの引用符囲み等）を修正してください。`
    });
    throw new Error(`Mermaid validation failed for: ${failedFiles.map(f => f.file).join(', ')}`);
  }
}

const DANGEROUS_HTML_TAGS = new Set([
  'script', 'iframe', 'object', 'embed', 'applet', 'form', 'input',
  'button', 'textarea', 'select', 'svg', 'math', 'style', 'link',
  'meta', 'base', 'frame', 'frameset'
]);

const URI_CHECKED_ATTRS = new Set([
  'href', 'src', 'action', 'formaction', 'data', 'poster', 'xlink:href'
]);

/**
 * Strips CommonMark/kramdown fenced code blocks (0-3 leading spaces, matching fence char & length).
 * @param {string} body Markdown body text
 * @returns {string} Body with fenced code blocks removed
 */
function stripFencedCodeBlocks(body) {
  const lines = body.split(/\r?\n/);
  const kept = [];
  let inFence = false;
  let fenceChar = '';
  let fenceLen = 0;

  for (const line of lines) {
    if (!inFence) {
      const openMatch = /^ {0,3}(`{3,}|~{3,})/.exec(line);
      const marker = openMatch?.[1];
      const info = openMatch ? line.slice(openMatch[0].length) : '';
      if (marker && (!marker.startsWith('`') || !info.includes('`'))) {
        inFence = true;
        fenceChar = marker[0];
        fenceLen = marker.length;
        continue;
      }
      kept.push(line);
    } else {
      const closeMatch = /^ {0,3}(`{3,}|~{3,})[ \t]*$/.exec(line);
      if (closeMatch?.[1].startsWith(fenceChar) && closeMatch[1].length >= fenceLen) {
        inFence = false;
      }
    }
  }

  return kept.join('\n');
}

/**
 * Decodes HTML character references commonly used to obfuscate URIs.
 * @param {string} value Raw attribute or URL string
 * @returns {string} Decoded string
 */
function decodeHtmlEntities(value) {
  const named = {
    colon: ':',
    tab: '\t',
    newline: '\n',
    amp: '&',
    lt: '<',
    gt: '>',
    quot: '"',
    apos: "'"
  };
  return value
    .replace(/&#x([0-9a-fA-F]+);?/g, (_, hex) => {
      const cp = Number.parseInt(hex, 16);
      return Number.isFinite(cp) && cp > 0 && cp <= 0x10ffff ? String.fromCodePoint(cp) : '';
    })
    .replace(/&#(\d+);?/g, (_, dec) => {
      const cp = Number.parseInt(dec, 10);
      return Number.isFinite(cp) && cp > 0 && cp <= 0x10ffff ? String.fromCodePoint(cp) : '';
    })
    .replace(/&([a-zA-Z]+);/g, (full, name) => named[name.toLowerCase()] ?? full);
}

/**
 * Returns the dangerous URI scheme label if the URI uses javascript:, vbscript:, or data:.
 * @param {string} rawUri Raw URI string
 * @returns {string|null} Matched scheme label or null
 */
function getDangerousUriScheme(rawUri) {
  const decoded = decodeHtmlEntities(rawUri);
  // Browsers strip ASCII whitespace and control characters before scheme parsing
  const normalized = decoded.replace(/[\u0000-\u0020\u007f]/g, '').toLowerCase();
  if (normalized.startsWith('javascript:')) return 'javascript:';
  if (normalized.startsWith('vbscript:')) return 'vbscript:';
  if (normalized.startsWith('data:')) return 'data:';
  return null;
}

function skipWs(text, index) {
  let i = index;
  while (i < text.length && /\s/.test(text[i])) i++;
  return i;
}

function readAttrValue(text, index) {
  let i = skipWs(text, index);
  const ch = text[i];
  if (ch === '"' || ch === "'") {
    i++;
    const valStart = i;
    while (i < text.length && text[i] !== ch) i++;
    const value = text.slice(valStart, i);
    return { value, nextIndex: text[i] === ch ? i + 1 : i };
  }
  const valStart = i;
  while (i < text.length && !/[\s>]/.test(text[i])) i++;
  return { value: text.slice(valStart, i), nextIndex: i };
}

function readSingleAttr(text, index) {
  let i = index;
  const attrStart = i;
  while (i < text.length && !/[\s=/>]/.test(text[i])) i++;
  const name = text.slice(attrStart, i);
  i = skipWs(text, i);
  if (text[i] !== '=') {
    return { attr: name ? { name, value: '' } : null, nextIndex: i };
  }
  const { value, nextIndex } = readAttrValue(text, i + 1);
  return { attr: name ? { name, value } : null, nextIndex };
}

function readTagHeader(text, startIndex) {
  let i = text[startIndex + 1] === '/' ? startIndex + 2 : startIndex + 1;
  const nameStart = i;
  if (i >= text.length || !/[a-zA-Z]/.test(text[i])) return null;
  while (i < text.length && /[a-zA-Z0-9-]/.test(text[i])) i++;
  // Autolinks like <https://...> have ':' immediately after the scheme; require whitespace, '/', or '>'
  if (i >= text.length || !/[\s/>]/.test(text[i])) return null;
  return { tagName: text.slice(nameStart, i), nextIndex: i };
}

function readTagAttributes(text, startIndex) {
  const attrs = [];
  let i = startIndex;
  while (i < text.length) {
    i = skipWs(text, i);
    if (i >= text.length) return null;
    if (text[i] === '>') return { attrs, endIndex: i + 1 };
    if (text.startsWith('/>', i)) return { attrs, endIndex: i + 2 };

    const { attr, nextIndex } = readSingleAttr(text, i);
    if (attr) attrs.push(attr);
    i = nextIndex === i ? i + 1 : nextIndex;
  }
  return null;
}

/**
 * Parses a single HTML tag starting at `<` if it is a valid open/close tag (not an autolink).
 * @param {string} text Input text
 * @param {number} startIndex Index of `<`
 * @returns {{tagName: string, attrs: Array<{name: string, value: string}>, endIndex: number}|null}
 */
function parseHtmlTagAt(text, startIndex) {
  const header = readTagHeader(text, startIndex);
  if (!header) return null;
  const parsed = readTagAttributes(text, header.nextIndex);
  if (!parsed) return null;
  return { tagName: header.tagName, attrs: parsed.attrs, endIndex: parsed.endIndex };
}

function stripYamlFrontmatter(content) {
  if (!content.startsWith('---\n') && !content.startsWith('---\r\n')) {
    return content;
  }
  const startOffset = content.startsWith('---\r\n') ? 5 : 4;
  const { index, length } = findFrontmatterEndMarker(content, startOffset);
  return index === -1 ? content : content.substring(index + length);
}

function findInlineCodeSpanEnd(text, startIndex, tickCount) {
  const closeRe = new RegExp(`(?<!\\\`)${'`'.repeat(tickCount)}(?!\\\`)`);
  const rest = text.slice(startIndex + tickCount);
  const closeMatch = closeRe.exec(rest);
  if (!closeMatch || rest.slice(0, closeMatch.index).includes('\n\n')) {
    return -1;
  }
  return startIndex + tickCount + closeMatch.index + tickCount;
}

function collectHtmlTagIssues(tag, issues) {
  const lowerTag = tag.tagName.toLowerCase();
  if (DANGEROUS_HTML_TAGS.has(lowerTag)) {
    issues.add(`禁止されたHTMLタグ: <${lowerTag}>`);
  }
  for (const attr of tag.attrs) {
    const lowerAttr = attr.name.toLowerCase();
    if (/^on[a-z]+$/.test(lowerAttr)) {
      issues.add(`インラインイベントハンドラ属性: ${lowerAttr}=`);
    }
    const scheme = URI_CHECKED_ATTRS.has(lowerAttr) && attr.value ? getDangerousUriScheme(attr.value) : null;
    if (scheme) {
      issues.add(`危険なURIスキーム: ${scheme}`);
    }
  }
}

function collectMarkdownLinkIssues(nonCodeText, issues) {
  const patterns = [
    /\]\(\s*(?:<([^>\n]+)>|([^\s)]+))/g,
    /^[ \t]{0,3}\[[^\]\n]+\]:[ \t]*(?:<([^>\n]+)>|([^\s]+))/gm
  ];
  for (const re of patterns) {
    let match;
    while ((match = re.exec(nonCodeText)) !== null) {
      const scheme = getDangerousUriScheme(match[1] || match[2]);
      if (scheme) {
        issues.add(`危険なMarkdownリンクURIスキーム: ${scheme}`);
      }
    }
  }
}

/**
 * Scans Markdown body (excluding YAML frontmatter and code blocks/spans) for
 * dangerous raw HTML tags, inline event handlers, or scriptable URI schemes.
 * Allows benign formatting tags such as <br>, <small>, <details>, and <summary>.
 * @param {string} content Markdown file content
 * @returns {Array<string>} List of detected security issues
 */
function findDangerousHtmlIssues(content) {
  const withoutFences = stripFencedCodeBlocks(stripYamlFrontmatter(content));
  const issues = new Set();
  const nonCodeChunks = [];
  let i = 0;

  while (i < withoutFences.length) {
    if (withoutFences[i] === '`') {
      let tickCount = 0;
      while (withoutFences[i + tickCount] === '`') tickCount++;
      const spanEnd = findInlineCodeSpanEnd(withoutFences, i, tickCount);
      if (spanEnd !== -1) {
        i = spanEnd;
        continue;
      }
      nonCodeChunks.push(withoutFences.slice(i, i + tickCount));
      i += tickCount;
      continue;
    }

    const tag = withoutFences[i] === '<' ? parseHtmlTagAt(withoutFences, i) : null;
    if (tag) {
      collectHtmlTagIssues(tag, issues);
      i = tag.endIndex;
      continue;
    }

    nonCodeChunks.push(withoutFences[i]);
    i++;
  }

  collectMarkdownLinkIssues(nonCodeChunks.join(''), issues);
  return Array.from(issues);
}

/**
 * Validates that modified Markdown files do not contain dangerous raw HTML or scriptable URIs.
 * @param {Array<string>} files List of changed files in the PR
 * @param {string} owner Repo owner
 * @param {string} repo Repo name
 * @param {number} prNumber PR number
 * @param {object} github GitHub Octokit client
 * @param {object} core GitHub Actions Core helper
 */
async function validateSafeHtml(files, owner, repo, prNumber, github, core) {
  const mdFiles = files.filter(f => f.endsWith('.md') && fs.existsSync(getPath(f)));
  if (mdFiles.length === 0) {
    return;
  }

  core.info(`Validating safe HTML in ${mdFiles.length} Markdown file(s)...`);
  const failedFiles = [];

  for (const file of mdFiles) {
    const content = fs.readFileSync(getPath(file), 'utf8');
    const issues = findDangerousHtmlIssues(content);
    if (issues.length > 0) {
      failedFiles.push({ file, issues });
    } else {
      core.info(`  ✅ Safe HTML check OK: ${file}`);
    }
  }

  if (failedFiles.length > 0) {
    const detailsText = failedFiles
      .map(({ file, issues }) => {
        const issueLines = issues.map(issue => `- ${issue}`).join('\n');
        return `### ${file}\n${issueLines}`;
      })
      .join('\n\n');
    const errorMsg = `❌ 危険な生HTML/スクリプト検証エラー\n\n${detailsText}`;
    core.error(errorMsg);
    await github.rest.issues.createComment({
      owner,
      repo,
      issue_number: prNumber,
      body: `${errorMsg}\n\n自動マージを中止しました。危険なHTMLタグ・イベントハンドラ・スクリプトURIを除去してください。`
    });
    throw new Error(`Safe HTML validation failed for: ${failedFiles.map(f => f.file).join(', ')}`);
  }
}

/**
 * Automatically fixes YAML formatting in frontmatter and pushes the changes.
 * @param {string} owner Repo owner
 * @param {string} repo Repo name
 * @param {number} prNumber PR number
 * @param {object} github GitHub Octokit client
 * @param {object} core GitHub Actions Core helper
 * @param {object} pr Pull request object
 */
async function autoFixYamlFormat(owner, repo, prNumber, github, core, pr) {
  core.info('Auto-fixing YAML formatting...');
  try {
    const cwd = prSrcPath ? { cwd: prSrcPath } : {};
    const commitLog = execSync('git log -1 --pretty=format:"%B"', cwd).toString();
    if (commitLog.includes('[skip ci]') && commitLog.includes('Auto-fix YAML formatting in frontmatter')) {
      core.warning('Detected a previous auto-fix commit. Bailing out to prevent infinite loop.');
      const errorMsg = '⚠️ YAMLフォーマットの自動修正を試みましたが、繰り返し失敗している可能性があります。[skip ci] タグを持つコミットがすでに存在するため、無限ループを防ぐために処理を中止しました。手動でフォーマットを確認してください。';
      await github.rest.issues.createComment({
        owner,
        repo,
        issue_number: prNumber,
        body: errorMsg
      });
      throw new Error('Auto-fix aborted to prevent infinite loop.');
    }

    // ベースの安全なスクリプトを実行し、PR側の reportsDir を環境変数で渡して修正
    execSync('node scripts/check_frontmatter.js --fix', {
      stdio: 'inherit',
      env: { ...process.env, REPORTS_DIR: prSrcPath ? `${prSrcPath}/_reports` : '_reports' }
    });

    execSync('git config user.name "github-actions[bot]"', cwd);
    execSync('git config user.email "github-actions[bot]@users.noreply.github.com"', cwd);
    execSync('git add _reports/ _trending/', cwd);

    const status = execSync('git status --porcelain _reports/ _trending/', cwd).toString();
    if (status.trim().length > 0) {
      execSync('git commit -m "Auto-fix YAML formatting in frontmatter [skip ci]"', cwd);
      const headBranch = pr.head.ref;
      const ghToken = process.env.GH_TOKEN;
      if (ghToken) {
        const basicAuth = Buffer.from(`x-access-token:${ghToken}`).toString('base64');
        execFileSync(
          '/usr/bin/git',
          ['-c', `http.https://github.com/.extraheader=AUTHORIZATION: basic ${basicAuth}`, 'push', 'origin', `HEAD:${headBranch}`],
          cwd
        );
      } else {
        execFileSync('/usr/bin/git', ['push', 'origin', `HEAD:${headBranch}`], cwd);
      }

      core.info('Changes have been pushed. Waiting 3 seconds for GitHub to update PR state...');
      await new Promise(resolve => setTimeout(resolve, 3000));

      await github.rest.issues.createComment({
        owner,
        repo,
        issue_number: prNumber,
        body: 'YAMLフォーマットの自動修正を適用しました。Auto-fixed YAML formatting.'
      });
    } else {
      core.info('No changes were made by the auto-fix.');
    }
  } catch (fixErr) {
    core.error(`Failed to auto-fix or push changes: ${fixErr.message}`);
    throw new Error(`Auto-fix failed: ${fixErr.message}`);
  }
}

/**
 * Main execution handler.
 */
module.exports = async ({ github, context, core }) => {
  const pr = context.payload.pull_request;
  if (!pr) {
    core.info('No pull_request payload available. Exiting.');
    return;
  }

  const prNumber = pr.number;
  const { owner, repo } = context.repo;
  const author = pr.user && pr.user.login;

  core.info(`PR #${prNumber} by ${author}`);

  if (!author) {
    core.info('No PR author found — skipping.');
    return;
  }

  if (!ALLOWED_AUTHORS.includes(author)) {
    core.info(`PR author (${author}) is not in allowed list (${ALLOWED_AUTHORS.join(', ')}) — skipping.`);
    return;
  }

  // Fetch PR files with pagination support
  let files = [];
  let page = 1;
  while (true) {
    let res;
    for (let attempt = 1; attempt <= 3; attempt++) {
      try {
        res = await github.rest.pulls.listFiles({ owner, repo, pull_number: prNumber, per_page: 100, page });
        break;
      } catch (err) {
        if (attempt === 3) throw err;
        core.info(`Error fetching files: ${err.message}. Retrying in ${attempt * 2} seconds...`);
        await new Promise(r => setTimeout(r, attempt * 2000));
      }
    }
    files = files.concat(res.data.map(f => f.filename));
    if (res.data.length < 100) break;
    page += 1;
  }

  if (files.length === 0) {
    core.info('No changed files found — skipping.');
    return;
  }

  core.info(`Changed files:\n${files.join('\n')}`);

  const allAllowedFiles = files.every(f => f.startsWith('_reports/') || f.startsWith('_trending/') || f === '_data/categories.yml' || f === '_data/integrations.yml');
  if (!allAllowedFiles) {
    core.info('At least one changed file is outside _reports/, _trending/, _data/categories.yml, or _data/integrations.yml — skipping auto-merge.');
    return;
  }

  // 1. Validate _data/categories.yml
  await validateCategoriesYaml(files, owner, repo, prNumber, github, core);
  await validateIntegrationsYaml(files, owner, repo, prNumber, github, core);

  // 2. Validate frontmatter of Markdown files
  const needsFix = await validateMarkdownFrontmatter(files, owner, repo, prNumber, github, core);

  core.info('All frontmatter validations passed.');

  // 2.5. Validate Mermaid syntax of Markdown files
  await validateMermaidSyntax(files, owner, repo, prNumber, github, core);

  // 2.6. Validate safe HTML (block <script>, event handlers, javascript: URIs outside code blocks)
  await validateSafeHtml(files, owner, repo, prNumber, github, core);

  // 3. Format fixing if required
  if (needsFix) {
    await autoFixYamlFormat(owner, repo, prNumber, github, core, pr);
  }

  // 4. Draft to Ready conversion if applicable
  if (pr.draft) {
    core.info('PR is draft and only touches reports/categories/integrations — converting to ready and adding comment.');
    const execFile = require('node:util').promisify(require('node:child_process').execFile);
    try {
      const { stdout, stderr } = await execFile('gh', ['pr', 'ready', String(prNumber)]);
      core.info(`gh pr ready output: ${stdout}`);
      if (stderr) core.warning(`gh pr ready stderr: ${stderr}`);
    } catch (error) {
      core.error(`Failed to mark PR as ready: ${error}`);
      throw error;
    }

    await github.rest.issues.createComment({ 
      owner, 
      repo, 
      issue_number: prNumber, 
      body: 'このドラフトPRは `_reports/`、`_trending/`、`_data/categories.yml`、または `_data/integrations.yml` のみを変更しているため、自動的にレビュー準備完了状態に変更され、マージされます。\n\nThis draft PR only modifies `_reports/`, `_trending/`, `_data/categories.yml`, or `_data/integrations.yml` and was automatically converted to ready-to-review; it will be merged automatically.' 
    });

    // Wait until state updates
    let attempts = 0;
    const maxAttempts = 3;
    let updatedPr;
    while (attempts < maxAttempts) {
      core.info(`Waiting for PR to be ready (attempt ${attempts + 1}/${maxAttempts})...`);
      await new Promise(resolve => setTimeout(resolve, 3000));
      try {
        const response = await github.rest.pulls.get({ owner, repo, pull_number: prNumber });
        updatedPr = response.data;
        if (!updatedPr.draft) {
          core.info('PR is now ready for review');
          break;
        }
      } catch (err) {
        core.warning(`Failed to get PR state (attempt ${attempts + 1}): ${err}`);
      }
      attempts++;
    }

    if (!updatedPr || updatedPr.draft) {
      throw new Error('Failed to convert PR from draft to ready');
    }
  }

  // 5. Perform the Merge
  core.info('Merging PR...');
  try {
    await github.rest.pulls.merge({ owner, repo, pull_number: prNumber, merge_method: 'squash' });
    await github.rest.issues.createComment({ 
      owner, 
      repo, 
      issue_number: prNumber, 
      body: 'Auto-merged: changes limited to `_reports/`, `_trending/`, `_data/categories.yml`, or `_data/integrations.yml`.' 
    });
    core.info('PR merged successfully.');

    core.info('Waiting 10 seconds before dispatching jekyll.yml...');
    await new Promise(resolve => setTimeout(resolve, 10000));

    try {
      core.info('Dispatching jekyll.yml workflow...');
      await github.rest.actions.createWorkflowDispatch({
        owner,
        repo,
        workflow_id: 'jekyll.yml',
        ref: 'main',
        inputs: {}
      });
      core.info('jekyll.yml dispatched successfully.');
    } catch (dispatchErr) {
      core.warning(`Failed to dispatch jekyll.yml: ${dispatchErr}`);
    }
  } catch (err) {
    core.error(`Failed to merge PR: ${err}`);
    throw err;
  }
};

module.exports.findDangerousHtmlIssues = findDangerousHtmlIssues;
