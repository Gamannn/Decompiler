import sys; sys.path.insert(0,'indep_eval/code_fix9a'); sys.path.insert(1,'.')
import repair as R
src = '''pragma solidity ^0.4.24;
contract Other {
    uint public potSize;            // other contract: must NOT change
    function f() public { potSize = 1; }
}
contract Game {
    Other o;
    uint256 private potSize = 0;   // potSize comment must stay
    string constant msgText = "potSize in a string";
    function bet() public payable {
        potSize = potSize + msg.value;
        require(o.potSize() >= 0);   // member access stays
        uint x = this.potSize();     // member call stays
    }
    function shadow(uint potSize) public pure returns (uint) { return potSize; }
    function potSize() public view returns (uint256) {
        return potSize;
    }
}
'''
L = src.splitlines(); ln = next(i for i,l in enumerate(L,1) if 'function potSize()' in l)
new, desc = R.propose_collision_rename(src, ln)
print(desc); print(new)
checks = {
 'other contract untouched': 'uint public potSize;            // other contract' in new and 'potSize = 1;' in new,
 'comment untouched': '// potSize comment must stay' in new,
 'string untouched': '"potSize in a string"' in new,
 'member access untouched': 'o.potSize()' in new and 'this.potSize()' in new,
 'function kept': 'function potSize() public view' in new,
 'decl renamed': 'uint256 private potSize_ = 0;' in new,
 'uses renamed': 'potSize_ = potSize_ + msg.value;' in new and 'return potSize_;' in new,
 'shadowing fn skipped': 'function shadow(uint potSize) public pure returns (uint) { return potSize; }' in new,
}
for k,v in checks.items(): print(('PASS ' if v else 'FAIL ')+k)
import evaluate as E; ok,_,e = E.compile_src(new, '0.4.26'); print('compiles:', ok, e[:120])
# public variable case
src2 = 'pragma solidity ^0.4.24;\ncontract C {\n    string constant public setX = "only admin";\n    uint x;\n    function setX(uint v) public { x = v; }\n}\n'
n2, d2 = R.propose_collision_rename(src2, 5); print(d2); print(n2)
print('compiles:', E.compile_src(n2,'0.4.26')[0])
