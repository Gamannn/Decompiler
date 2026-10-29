pragma solidity ^0.4.18;

library SafeMath { function safeSub(uint256 a0, uint256 a1) internal pure returns (uint256) { return a0 + a1; } function safeAdd(uint256 a0, uint256 a1) internal pure returns (uint256) { return a0 + a1; } }

contract ContractReceiver {

    struct TKN {
        address sender;
        uint value;
        bytes data;
        bytes4 sig;
    }

    function tokenFallback(address _from, uint _value, bytes _data) public {
      TKN memory tkn;
      tkn.sender = _from;
      tkn.value = _value;
      tkn.data = _data;
      uint32 u = uint32(_data[3]) + (uint32(_data[2]) << 8) + (uint32(_data[1]) << 16) + (uint32(_data[0]) << 24);
      tkn.sig = bytes4(u);

    }
}

contract Bitcratic {
    string public name;
    uint8 public decimals;
    string public symbol;
    address public _owner;
    address public dev;
    uint256 private initialSupply;
    uint256 private payRate;
    uint256 public tokens;
    uint256 public _totalSupply;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner{
        require(msg.sender == _owner);
        _;
    }

    function updateTokenBalance(uint256 newTokens) public onlyOwner{
        tokens = safeAdd(tokens,newTokens);
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c){
        c = a + b;
        assert(c >= a);
        return c;
    }
    function changeOwner(address newOwner) public onlyOwner{
        _owner = newOwner;
    }
    function transfer(address _to, uint256 _value) public {
        require(balanceOf[msg.sender] >= _value);

        bytes memory empty;
        address sender = msg.sender;
        balanceOf[sender] = safeSub(balanceOf[sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(sender, _to, _value, empty);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
    }
    event Transfer(address indexed from, address indexed to, uint256 value, bytes data);
    function transfer(address _to, uint256 _value, bytes _data) public {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = SafeMath.safeAdd(balanceOf[_to], _value);
        emit Transfer( msg.sender, _to, _value);
        if(isContract(_to)) {
            ContractReceiver receiver = ContractReceiver(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }
    }
    function isContract(address _addr) private view returns(bool is_contract){
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function safeAssert(bool assertion) internal pure {
        if (!assertion) revert();
    }
    function safeWithdrawal(address target, uint256 amount) onlyOwner public {
        uint256 weiAmount = amount * 1 ether;
        require(weiAmount < this.balance);
        target.transfer(weiAmount);
    }
    function changePayRate(uint256 newPayRate) public onlyOwner{
        require(newPayRate >= 0);
        payRate = newPayRate;
    }
    function () payable public {
        updateTokenBalance(0);
    }
}
