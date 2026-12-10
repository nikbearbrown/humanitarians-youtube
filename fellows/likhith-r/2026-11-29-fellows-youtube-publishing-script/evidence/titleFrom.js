// "MCPProtocol_LikhithR" -> "MCP Protocol" (strips extension and the Fellow name, then
// splits camelCase into words). Falls back to the raw file name if nothing is left.
// Also enforces YouTube's title rules (<= 100 chars, no < or >) so a title never causes
// a guaranteed, permanent upload failure that would otherwise waste all MAX_ATTEMPTS retries.
function titleFrom_(fileName, fellow) {
  const noExt = fileName.replace(/\.[^.]+$/, '');
  const fellowSuffix = new RegExp('_?' + fellow.replace(/\s+/g, '') + '$', 'i');
  const base = noExt.replace(fellowSuffix, '');
  const spaced = base.replace(/([a-z0-9])([A-Z])/g, '$1 $2');
  const title = (spaced.trim() || fileName).replace(/[<>]/g, '');
  return title.slice(0, 100);
}
if (typeof module !== 'undefined') module.exports = { titleFrom_ };
