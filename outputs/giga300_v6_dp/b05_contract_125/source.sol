pragma solidity ^0.4.24;

contract SweepableTokenReceiver {
    function onReceiveSweepableToken(address _tokenAddress, uint _amount) external;
}

contract SweepableTokenHolder {
    address;
    Token private tokenContract;
}

contract Token {
    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);

    function totalSupply() public constant returns (uint);
    function balanceOf(address _owner) public constant returns (uint);
    function transfer(address _to, uint _value) public returns (bool);
    function transferFrom(address _from, address _to, uint _value) public returns (bool);
    function approve(address _spender, uint _value) public returns (bool);
    function allowance(address _owner, address _spender) public constant returns (uint);
    function sweep(address _sweepableTokenReceiver, uint _amount) external returns (bool success) {
        SweepableTokenReceiver receiver = SweepableTokenReceiver(_sweepableTokenReceiver);
        return receiver.onReceiveSweepableToken(tokenContract, _amount);
    }
    function tokenFallback(address _sender, uint _value, bytes _data) external {}
    function () payable public {
        tokenContract.transfer(msg.sender, msg.value);
    }
}

