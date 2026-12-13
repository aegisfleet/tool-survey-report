const assert = require('node:assert');
const { findDangerousHtmlIssues } = require('../../.github/workflows/scripts/auto-merge.js');

console.log('Running auto-merge HTML security tests...');

const safeCases = [
  {
    name: 'Standard report with benign HTML tags and autolinks',
    content: [
      '---',
      'title: "Test Tool"',
      'tool_name: "Test Tool"',
      '---',
      '',
      'Line 1<br>Line 2 <small>(note)</small>',
      '<details><summary>More info</summary>',
      'Visit <https://example.com> for details.',
      '</details>',
    ].join('\n'),
  },
  {
    name: 'Technical report mentioning script tags inside code blocks and inline code',
    content: [
      '---',
      'title: "XSS Scanner"',
      'tool_name: "XSS Scanner"',
      '---',
      '',
      'Detects `<script>alert(1)</script>` and `onload=evil()`.',
      '',
      '```html',
      '<script src="https://example.com/app.js"></script>',
      '<iframe src="https://example.com"></iframe>',
      '```',
    ].join('\n'),
  },
];

const unsafeCases = [
  {
    name: 'Raw <script> tag in body',
    content: '---\ntitle: "Bad"\n---\n\nHello <script>alert(1)</script>',
  },
  {
    name: 'Case-insensitive <IFRAME> tag in body',
    content: '---\ntitle: "Bad"\n---\n\n<IFRAME src="https://evil.example"></IFRAME>',
  },
  {
    name: 'Inline event handler on benign tag',
    content: '---\ntitle: "Bad"\n---\n\n<details open ontoggle="alert(1)"><summary>x</summary></details>',
  },
  {
    name: 'javascript: URI in Markdown link',
    content: '---\ntitle: "Bad"\n---\n\n[Click me](javascript:alert(1))',
  },
  {
    name: 'javascript: URI in HTML anchor',
    content: '---\ntitle: "Bad"\n---\n\n<a href="javascript:alert(1)">Click</a>',
  },
  {
    name: 'Raw <svg onload=...>',
    content: '---\ntitle: "Bad"\n---\n\n<svg onload="alert(1)"></svg>',
  },
];

let failed = false;

for (const tc of safeCases) {
  try {
    const issues = findDangerousHtmlIssues(tc.content);
    assert.strictEqual(issues.length, 0, `Expected 0 issues, got: ${issues.join(', ')}`);
    console.log(`✅ Passed (safe): ${tc.name}`);
  } catch (err) {
    console.error(`❌ Failed (safe): ${tc.name} - ${err.message}`);
    failed = true;
  }
}

for (const tc of unsafeCases) {
  try {
    const issues = findDangerousHtmlIssues(tc.content);
    assert(issues.length > 0, 'Expected at least 1 issue, got 0');
    console.log(`✅ Passed (blocked): ${tc.name} -> ${issues.join('; ')}`);
  } catch (err) {
    console.error(`❌ Failed (blocked): ${tc.name} - ${err.message}`);
    failed = true;
  }
}

if (failed) {
  process.exit(1);
}
console.log('All auto-merge HTML security tests passed!');
