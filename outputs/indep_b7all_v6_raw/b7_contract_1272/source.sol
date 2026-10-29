pragma solidity ^0.4.11;

contract Token {
    string public standard;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public getOwner;
    bool public isLocked;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyPayloadSize(uint numwords) {
       if(msg.data.length < numwords * 32 + 4) {
         throw;
       }
       _;
    }
    modifier ownerOnly{
        if(isOwner(msg.sender)){
            _
        }
    }

    function approve(address _spender, uint256 _value)
      returns (bool success) {
        return super.approve(_spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success){
        if(isLocked)throw;
        return super.transferFrom(_from,_to,_value);
    }
    function isOwner(address addr) constant returns(bool){
        return getOwner == addr;
    }
    function issue(address target, uint256 amount) ownerOnly returns(bool success){
        require(msg.data.length == 100);
        if(balanceOf[target] + amount >= balanceOf[target]){
            throw;
        }

        balanceOf[target] += amount;
        totalSupply += amount;

        Transfer(0, this, amount);
        Transfer(this, target, amount);

        return true;
    }
    function retreiveTokens(address tokenAddress){
        if(getOwner != msg.sender)throw;
        ERC20Token token = ERC20Token(tokenAddress);
        uint amount = token.balanceOf(this);
        if(amount > 0){
            token.transfer(getOwner, amount);
        }
    }
    function unlock() returns(bool success){
        if(!isOwner(msg.sender)){
            throw;
        }

        isLocked = false;
        return !isLocked;
    }
    function transfer(address _to, uint256 _value)
        returns (bool success) {

        require(!isLocked);

        return super.transfer(_to, _value);
    }
    function transferOwnership(address newOwner) ownerOnly {
        getOwner = newOwner;
    }
}

