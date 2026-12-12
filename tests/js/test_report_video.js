const assert = require('node:assert');
const {
  extractYouTubeId,
  resolveInitialMode,
  buildEmbedUrl,
  buildWatchUrl,
} = require('../../assets/js/report-video.js');

// extractYouTubeId tests
assert.strictEqual(extractYouTubeId('https://youtu.be/fhiOxVIyKEs'), 'fhiOxVIyKEs');
assert.strictEqual(extractYouTubeId('https://youtu.be/zJbbDmBT-jU?si=abc123'), 'zJbbDmBT-jU');
assert.strictEqual(extractYouTubeId('https://www.youtube.com/watch?v=fhiOxVIyKEs&t=10s'), 'fhiOxVIyKEs');
assert.strictEqual(extractYouTubeId('https://m.youtube.com/watch?v=zJbbDmBT-jU'), 'zJbbDmBT-jU');
assert.strictEqual(extractYouTubeId('https://www.youtube.com/shorts/zJbbDmBT-jU'), 'zJbbDmBT-jU');
assert.strictEqual(extractYouTubeId('https://www.youtube-nocookie.com/embed/fhiOxVIyKEs'), 'fhiOxVIyKEs');
assert.strictEqual(extractYouTubeId('fhiOxVIyKEs'), 'fhiOxVIyKEs');
assert.strictEqual(extractYouTubeId('https://example.com/watch?v=fhiOxVIyKEs'), '');
assert.strictEqual(extractYouTubeId('not-a-url'), '');
assert.strictEqual(extractYouTubeId(''), '');

// resolveInitialMode tests
assert.strictEqual(resolveInitialMode('fhiOxVIyKEs', 'zJbbDmBT-jU', false), 'landscape');
assert.strictEqual(resolveInitialMode('fhiOxVIyKEs', 'zJbbDmBT-jU', true), 'shorts');
assert.strictEqual(resolveInitialMode('fhiOxVIyKEs', '', true), 'landscape');
assert.strictEqual(resolveInitialMode('', 'zJbbDmBT-jU', false), 'shorts');
assert.strictEqual(resolveInitialMode('', '', false), '');

// URL builders
assert.strictEqual(
  buildEmbedUrl('fhiOxVIyKEs'),
  'https://www.youtube-nocookie.com/embed/fhiOxVIyKEs?autoplay=1&rel=0&modestbranding=1',
);
assert.strictEqual(buildWatchUrl('fhiOxVIyKEs', 'landscape'), 'https://youtu.be/fhiOxVIyKEs');
assert.strictEqual(buildWatchUrl('zJbbDmBT-jU', 'shorts'), 'https://www.youtube.com/shorts/zJbbDmBT-jU');

console.log('test_report_video.js passed!');
