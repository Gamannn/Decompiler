pragma solidity ^0.4.24;

contract PostboyTokenMiddleware {
    address public adminAddress_1;
    address public adminAddress_2;
    address public adminAddress_3;
    PostboyToken public token;
    modifier isAdmin() {
        require(msg.sender == adminAddress_1 || msg.sender == adminAddress_2 || msg.sender == adminAddress_3);
        _;
    }

    function () external payable {
    }
    function transferDividends() isAdmin public {
        token.sendDividends.value(address(this).balance)();
    }
}

