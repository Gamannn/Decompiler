pragma solidity ^0.4.24;

contract EternalLiberation {
    uint public doomsday;
    address owner;
    address public savior;
    uint public blessings;
    uint public tithes;
    uint public lifePoints;
    event BlessingClaimed(address indexed beneficiary, uint amount);
    modifier onlyOwner { if (msg.sender == owner) _; }
    modifier onlySavior { if (msg.sender == savior) _; }

    function WithdrawTithes() external {
        uint amount = tithes;
        tithes = 0;
        owner.transfer(amount);
    }
    function ClaimBlessings() external onlySavior {

        require(block.timestamp > doomsday);

        uint blessingShare = blessings / 10;
        uint titheShare = tithes / 10;

        msg.sender.transfer(blessingShare);
        savior.transfer(titheShare);

        savior = msg.sender;
        doomsday = block.timestamp + 1 days;
        blessings = 0;
    }
    function ExtendLife() payable public {
        require(msg.value >= 0.000001 ether);
        require(block.timestamp <= doomsday);

        blessings += (msg.value * 8) / 10;
        tithes += (msg.value * 2) / 10;

        savior = msg.sender;
        doomsday = block.timestamp + 1 hours;
        lifePoints++;
    }
}

