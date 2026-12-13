const assert = require('node:assert');
const { findDangerousHtmlIssues } = require('../../.github/workflows/scripts/auto-merge.js');

console.log('Running auto-merge HTML security tests...');

const wrap = (body) => `---\ntitle: "Test"\ntool_name: "Test"\n---\n\n${body}`;

const safeCases = [
  [
    'Standard report with benign HTML tags and autolinks',
    wrap(
      'Line 1<br>Line 2 <small>(note)</small>\n' +
        '<details><summary>More info</summary>\n' +
        'Visit <https://example.com/?a=1&one=2> for details.\n' +
        '<a title="Option one=2" href="https://example.com">link</a>\n' +
        '</details>',
    ),
  ],
  [
    'Technical report mentioning script tags inside code blocks and inline code',
    wrap(
      'Detects `<script>alert(1)</script>` and `onload=evil()`.\n\n' +
        '````markdown\n```html\n<script src="https://example.com/app.js"></script>\n```\n' +
        '<iframe src="https://example.com"></iframe>\n````',
    ),
  ],
];

const unsafeCases = [
  ['Raw <script> tag in body', wrap('Hello <script>alert(1)</script>')],
  ['Case-insensitive <IFRAME> tag in body', wrap('<IFRAME src="https://evil.example"></IFRAME>')],
  ['Four-space indented fake fence does not hide <script>', wrap('    ```\n\n<script>alert(1)</script>\n\n    ```')],
  [
    'Backticks inside HTML attributes cannot hide javascript: href',
    wrap('<a title="`" href="javascript:alert(1)" data-x="`">x</a>'),
  ],
  ['Inline event handler on benign tag', wrap('<details open ontoggle="alert(1)"><summary>x</summary></details>')],
  ['javascript: URI in Markdown link', wrap('[Click me](javascript:alert(1))')],
  ['Angle-bracketed javascript: URI in Markdown link', wrap('[x](<javascript:alert%281%29>)')],
  ['Reference-style link definition with javascript: URI', wrap('[x][r]\n\n[r]: javascript:alert%281%29')],
  [
    'data:text/html URI with comma in HTML anchor and Markdown link',
    wrap('<a href="data:text/html,hello">x</a> [y](data:text/html,world)'),
  ],
  ['HTML entity obfuscated javascript: URI', wrap('<a href="jav&#x61;script:alert(1)">x</a>')],
  ['Control-char/tab obfuscated javascript: URI', wrap('<a href="java&#x09;script:alert(1)">x</a>')],
  ['Raw <svg onload=...>', wrap('<svg onload="alert(1)"></svg>')],
];

function runGroup(cases, expectUnsafe) {
  let hasFailure = false;
  for (const [name, content] of cases) {
    try {
      const issues = findDangerousHtmlIssues(content);
      if (expectUnsafe) {
        assert(issues.length > 0, 'Expected at least 1 issue, got 0');
        console.log(`✅ Passed (blocked): ${name} -> ${issues.join('; ')}`);
      } else {
        assert.strictEqual(issues.length, 0, `Expected 0 issues, got: ${issues.join(', ')}`);
        console.log(`✅ Passed (safe): ${name}`);
      }
    } catch (err) {
      console.error(`❌ Failed: ${name} - ${err.message}`);
      hasFailure = true;
    }
  }
  return hasFailure;
}

if (runGroup(safeCases, false) || runGroup(unsafeCases, true)) {
  process.exit(1);
}
console.log('All auto-merge HTML security tests passed!');
