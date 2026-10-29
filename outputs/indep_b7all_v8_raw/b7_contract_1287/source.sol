pragma solidity ^0.4.11;

contract FlushTokenSale {
    address public parentAddress;
}

contract Token {
    uint256 public totalSupply;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);
    function flushTokens(address tokenContract) external {
        if(parentAddress != msg.sender) throw;
        FlushToken token = FlushToken(tokenContract);
        uint256 amount = token.balanceOf(this);
        if(amount == 0) return;
        token.transfer(parentAddress, amount);
        Transfer(tokenContract, amount);
    }
    function flush() external {
        if(!parentAddress.send(this.balance)) throw;
    }
}

contract FlushToken is Token {

    function flush() external returns (bool success) {
        if(msg.sender != owner) throw;
        return super.flush();
    }

}

