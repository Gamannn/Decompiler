pragma solidity ^0.4.24;

contract Ethero {
    address owner;
    uint public investFund;
    uint constant public ReturnEthToEthero = 95;
    event Invest(address indexed _investor, uint _value);
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function () external payable{
        investFund += msg.value;
        emit Invest(msg.sender, msg.value);
    }
    function ethero() public view returns (address){
        return owner;
    }
}

