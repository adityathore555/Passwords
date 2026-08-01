#!/usr/bin/env node
/**
 * Strong Password Generator (Node.js)
 * Uses the crypto module for cryptographically secure randomness.
 */

const crypto = require("crypto");

const WORDLIST = [
  "correct", "horse", "battery", "staple", "velvet", "tunnel", "mango",
  "bicycle", "cloud", "pepper", "granite", "willow", "canyon", "ember",
  "harbor", "lantern", "meadow", "orbit", "quartz", "ripple", "summit",
  "thistle", "umbra", "violet", "whisper", "yonder", "zephyr", "amber",
  "birch", "coral", "delta", "fjord", "glacier", "haven",
];

const UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
const LOWER = "abcdefghijklmnopqrstuvwxyz";
const DIGITS = "0123456789";
const SYMBOLS = "!@#$%^&*()-_=+[]{}";

function secureRandomInt(max) {
  return crypto.randomInt(0, max);
}

function secureChoice(str) {
  return str[secureRandomInt(str.length)];
}

function shuffle(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = secureRandomInt(i + 1);
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function generateRandomPassword(length = 16, useSymbols = true) {
  if (length < 8) throw new Error("Password length should be at least 8 characters.");

  let alphabet = UPPER + LOWER + DIGITS;
  if (useSymbols) alphabet += SYMBOLS;

  const chars = [
    secureChoice(UPPER),
    secureChoice(LOWER),
    secureChoice(DIGITS),
  ];
  if (useSymbols) chars.push(secureChoice(SYMBOLS));

  while (chars.length < length) {
    chars.push(secureChoice(alphabet));
  }

  return shuffle(chars).join("");
}

function generatePassphrase(numWords = 4, separator = "-", addNumber = true) {
  const words = [];
  for (let i = 0; i < numWords; i++) {
    const word = secureChoice(WORDLIST);
    words.push(word[0].toUpperCase() + word.slice(1));
  }
  let phrase = words.join(separator);
  if (addNumber) {
    phrase += separator + (secureRandomInt(90) + 10);
  }
  return phrase;
}

// CLI usage
if (require.main === module) {
  const args = process.argv.slice(2);
  const mode = args.includes("--passphrase") ? "passphrase" : "random";
  const count = args.includes("--count")
    ? parseInt(args[args.indexOf("--count") + 1], 10)
    : 1;

  for (let i = 0; i < count; i++) {
    if (mode === "passphrase") {
      console.log(generatePassphrase());
    } else {
      console.log(generateRandomPassword());
    }
  }
}

module.exports = { generateRandomPassword, generatePassphrase };
