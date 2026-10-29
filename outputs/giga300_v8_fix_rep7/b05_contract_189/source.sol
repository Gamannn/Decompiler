pragma solidity ^0.4.16;

contract MicroDivsToken {
    address owner;
    bool public withdrawMicroDivs = false;
    event TokenPurchase(
        address indexed purchaser,
        address indexed beneficiary,
        uint256 value,
        uint256 amount
    );

    function () payable external {}
    function buyTokensWithProperEvent(address beneficiary, uint8 vrfProof) public payable {

        uint256 ethValue = msg.value;
        uint256 tokenAmount = this.balance - ethValue;

        MicroDivsToken microDivsTokenInstance = MicroDivsToken(owner);
        microDivsTokenInstance.buyTokens(beneficiary, msg.sender, vrfProof);

        uint256 newBalance = this.balance - ethValue;
        emit TokenPurchase(msg.sender, beneficiary, ethValue, tokenAmount - newBalance);
    }
}

