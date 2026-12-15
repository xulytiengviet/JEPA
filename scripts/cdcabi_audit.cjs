// SPDX-License-Identifier: Apache-2.0
const L=require("./intact_micro.cjs")();
const C=require("./cdcabi_bridge.cjs")();
const args=process.argv.slice(2);
if(args.length===1&&args[0]==="--check"){console.log(JSON.stringify({cdc:C.checks(),intact:L.checks()},null,2));}
else if(args.length===0){console.log(JSON.stringify(C.audit(L),null,2));}
else{throw Error("Usage: node scripts/cdcabi_audit.cjs [--check]");}
