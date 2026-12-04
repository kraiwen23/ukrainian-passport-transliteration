/*! ua-translit — Ukrainian Cyrillic -> Latin by the official table of CMU Resolution No. 55 (27.01.2010).
 * Zero dependencies. MIT License. Online: https://podatkyua.com/transliteratsiia/ */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.uaTranslit = factory();
})(typeof self !== "undefined" ? self : this, function () {
  // letter: latin  or  [at the start of a word, in other positions]
  const TABLE = {"а":"a","б":"b","в":"v","г":"h","ґ":"g","д":"d","е":"e","є":["ye","ie"],"ж":"zh","з":"z","и":"y",
    "і":"i","ї":["yi","i"],"й":["y","i"],"к":"k","л":"l","м":"m","н":"n","о":"o","п":"p","р":"r","с":"s","т":"t",
    "у":"u","ф":"f","х":"kh","ц":"ts","ч":"ch","ш":"sh","щ":"shch","ь":"","ю":["yu","iu"],"я":["ya","ia"],
    "'":"","’":"","ʼ":""};
  const APOS = "'’ʼ";
  const isUpper = (c) => !!c && c !== c.toLowerCase();
  function translit(text) {
    let out = "", start = true;
    const low = text.toLowerCase();
    for (let i = 0; i < low.length; i++) {
      const ch = low[i];
      if (!(ch in TABLE)) { out += text[i]; start = !/\p{L}/u.test(ch) && !APOS.includes(ch); continue; }
      let v = TABLE[ch];
      if (Array.isArray(v)) v = start ? v[0] : v[1];
      if (ch === "г" && i && low[i - 1] === "з") v = "gh"; // "зг" -> "zgh"
      if (isUpper(text[i]) && v) v = (isUpper(text[i + 1]) || isUpper(text[i - 1])) ? v.toUpperCase() : v[0].toUpperCase() + v.slice(1);
      out += v; start = false;
    }
    return out;
  }
  function slug(text) { return translit(text).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, ""); }
  return { translit, slug, TABLE };
});
