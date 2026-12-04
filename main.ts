import { copyFileSync } from 'node:fs';
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

const SOURCE_PATH = new URL('./entry.png', import.meta.url);
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const DEST_PATH = join(OUTPUT_DIR, 'entry.png');

copyFileSync(SOURCE_PATH, DEST_PATH);

const fd = openSync(DEST_PATH, 'r');
let fileSize: number;
let header: Buffer;

try {
  fileSize = fstatSync(fd).size;
  const readLimit = Math.min(fileSize, 4 * 1024 * 1024);
  header = Buffer.alloc(readLimit);
  const bytesRead = readSync(fd, header, 0, readLimit, 0);
  header = header.subarray(0, bytesRead);
} finally {
  closeSync(fd);
}

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function readU32BE(buf: Buffer, offset: number): number {
  return (buf[offset]! << 24) | (buf[offset + 1]! << 16) | (buf[offset + 2]! << 8) | buf[offset + 3]!;
}

let hasError = false;
const errorLines: string[] = [];

if (fileSize > MAX_BYTES) {
  hasError = true;
  errorLines.push(`FAIL entry.png ${fileSize} bytes exceeds ${MAX_BYTES} byte limit`);
}

if (header.length < 24) {
  hasError = true;
  errorLines.push('FAIL entry.png too small to contain PNG header');
} else {
  const magicMatch = PNG_MAGIC.every((byte, idx) => header[idx] === byte);
  if (!magicMatch) {
    hasError = true;
    errorLines.push('FAIL entry.png missing PNG magic bytes (0x89504E47)');
  } else {
    const ihdrType = header.subarray(12, 16).toString('ascii');
    if (ihdrType !== 'IHDR') {
      hasError = true;
      errorLines.push('FAIL entry.png missing IHDR chunk');
    } else {
      const width = readU32BE(header, 16);
      const height = readU32BE(header, 20);
      if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
        hasError = true;
        errorLines.push(`FAIL entry.png dimensions ${width}x${height} do not match required ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`);
      }
    }
  }
}

if (hasError) {
  for (const line of errorLines) {
    console.error(line);
  }
  process.exit(1);
} else {
  console.log(`PASS entry.png ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT} ${fileSize.toLocaleString('en-US')} bytes`);
  process.exit(0);
}
