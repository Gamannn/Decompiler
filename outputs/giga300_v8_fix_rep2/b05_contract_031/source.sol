pragma solidity ^0.4.23;

contract EtherDistribution {
    address public owner;
    uint public getCurrentBalance;
    event Transfer(address indexed _to, uint256 _value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function () external payable {}
    function distribution()
    onlyOwner()
    public
    {
        owner.transfer(address(this).balance);
    }
}

