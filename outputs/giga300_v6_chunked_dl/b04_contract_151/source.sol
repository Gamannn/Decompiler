pragma solidity ^0.4.24;

contract DividendTokenInterface {
    function balanceOf(address _owner) constant returns (uint256);
    function transfer(address _to, uint256 _value) returns (bool);
}

contract DividendDistributor {
    address public adminAddress_1;
    address public adminAddress_2;
    address public adminAddress_3;
    DividendTokenInterface public token;
    modifier onlyAdmin(){
        require(msg.sender == adminAddress_1 || msg.sender == adminAddress_2 || msg.sender == adminAddress_3);
        _;
    }

    function () payable{
    }
    function transferDividends() payable onlyAdmin external {
        token.transfer(adminAddress_1, this.balance);
    }
}

