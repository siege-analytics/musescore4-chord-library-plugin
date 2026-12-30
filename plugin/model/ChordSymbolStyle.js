.pragma library

// #539 - how chord symbols are written on screen.
//
// Display only. Stored names, ids, chord qualities and the text written into a
// score are never changed by this.
//
//   standard  the library's own names (Cm7b5, C7b9)
//   sher      New Real Book / Brandt-Roemer (Cmi7(b5), C7(b9), CMA7)
//   compact   symbols (Cø7, C7b9, C∆7, C-7)

// library suffix -> [sher, compact]
var SUFFIXES = {
    "maj":      ["", ""],
    "min":      ["mi", "-"],
    "aug":      ["+", "+"],
    "dim":      ["°", "°"],
    "maj7":     ["MA7", "∆7"],
    "maj9":     ["MA9", "∆9"],
    "maj13":    ["MA13", "∆13"],
    "maj7#5":   ["MA7(#5)", "∆7#5"],
    "maj7#11":  ["MA7(#11)", "∆7#11"],
    "m":        ["mi", "-"],
    "m6":       ["mi6", "-6"],
    "m7":       ["mi7", "-7"],
    "m9":       ["mi9", "-9"],
    "m11":      ["mi11", "-11"],
    "min6":     ["mi6", "-6"],
    "min7":     ["mi7", "-7"],
    "min9":     ["mi9", "-9"],
    "min11":    ["mi11", "-11"],
    "m7b5":     ["mi7(b5)", "ø7"],
    "dim7":     ["°7", "°7"],
    "m(maj7)":  ["mi(MA7)", "-∆7"],
    "mMaj7":    ["mi(MA7)", "-∆7"],
    "m(maj9)":  ["mi(MA9)", "-∆9"],
    "6/9":      ["6/9", "69"],
    "69":       ["6/9", "69"],
    "maj69":    ["6/9", "69"],
    "7b5":      ["7(b5)", "7b5"],
    "7#5":      ["7(#5)", "+7"],
    "7b9":      ["7(b9)", "7b9"],
    "7#9":      ["7(#9)", "7#9"],
    "7#11":     ["7(#11)", "7#11"],
    "7b13":     ["7(b13)", "7b13"],
    "13b9":     ["13(b9)", "13b9"],
    "13#9":     ["13(#9)", "13#9"],
    "7b5b9":    ["7(b5,b9)", "7b5b9"],
    "7b5(b9)":  ["7(b5,b9)", "7b5b9"],
    "7b5#9":    ["7(b5,#9)", "7b5#9"],
    "7b5(#9)":  ["7(b5,#9)", "7b5#9"],
    "7#5b9":    ["7(#5,b9)", "+7b9"],
    "7#5(b9)":  ["7(#5,b9)", "+7b9"],
    "7#5#9":    ["7(#5,#9)", "+7#9"],
    "7#5(#9)":  ["7(#5,#9)", "+7#9"],
    "7b9sus4":  ["7sus4(b9)", "7sus4b9"]
}

var STYLES = ["standard", "sher", "compact"]

// "Cm7b5 — Fret 3 — Drop 2" -> "Cmi7(b5) — Fret 3 — Drop 2". Anything not
// recognised (plain 7, sus, 6, 13, quartal, custom names) is left as it is.
function formatName(name, style) {
    var column = style === "sher" ? 0 : style === "compact" ? 1 : -1
    if (column < 0 || !name) return name || ""
    var cut = name.indexOf(" — ")
    var symbol = cut < 0 ? name : name.slice(0, cut)
    var rest = cut < 0 ? "" : name.slice(cut)
    var match = /^([A-G](?:#|b)?)(.*)$/.exec(symbol)
    if (!match || !SUFFIXES.hasOwnProperty(match[2])) return name
    return match[1] + SUFFIXES[match[2]][column] + rest
}
