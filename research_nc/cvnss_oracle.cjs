// SPDX-License-Identifier: LicenseRef-JEPA-NC-1.0
"use strict";
const fs=require("node:fs"),crypto=require("node:crypto"),vm=require("node:vm");
const SHA="8137cdf0949444f5e7cec215befc9391d768701c9dafc5f93adcf3d0e58ba708";
function load(path){const bytes=fs.readFileSync(path);if(crypto.createHash("sha256").update(bytes).digest("hex")!==SHA)throw Error("oracle hash mismatch");const ctx=vm.createContext({module:{exports:{}}});vm.runInContext(bytes.toString("utf8"),ctx,{timeout:5000});const o=ctx.module.exports;if(o.VERSION!=="5.0.0-audit-safe"||!o.selfTest().ok)throw Error("oracle selftest");return o}
function encode(o,source){if(typeof source!=="string"||Buffer.from(source,"utf8").toString("utf8")!==source)throw Error("invalid Unicode");return {schema:"cdc-ir/0.1",oracle_sha256:SHA,mode:"lossless-source",source,cvss:o.fromCqn(source).cvss}}
function decode(o,ir){if(ir.schema!=="cdc-ir/0.1"||ir.mode!=="lossless-source"||ir.oracle_sha256!==SHA||encode(o,ir.source).cvss!==ir.cvss)throw Error("invalid IR");return ir.source}
module.exports={load,encode,decode};if(require.main===module){let [path,...words]=process.argv.slice(2);let o=load(path),ir=encode(o,words.join(" "));if(decode(o,ir)!==ir.source)throw Error("roundtrip");console.log(JSON.stringify({selfTest:o.selfTest(),ir},null,2))}
