// Width and height of a PNG from its IHDR chunk.
import { readFileSync } from "node:fs";
export function PNG(path) {
  const b = readFileSync(path);
  return [b.readUInt32BE(16), b.readUInt32BE(20)];
}
