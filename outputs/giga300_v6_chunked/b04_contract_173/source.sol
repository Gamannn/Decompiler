pragma solidity ^0.4.24;

contract EternalEthereum {
    uint public doomsday;
    address public savior;
    address owner;
    uint public blessings;
    uint public tithes;
    uint public lifePoints;
    event BlessingClaimed(address indexed beneficiary, uint amount);
    event LifeExtended(address indexed beneficiary, uint amount);
    event TithesWithdrawn(address indexed beneficiary, uint amount);
    modifier onlySaviorOrOwner {
        require(msg.sender == savior || msg.sender == owner);
        _;
    }

    function WithdrawTithes() external {
        uint amount = tithes;
        tithes = 0;
        if (!savior.send(amount)) revert();
    }
    function ClaimBlessings() external {
        require(owner == msg.sender);
        require(block.timestamp > doomsday);

        uint blessingShare = blessings * 9 / 10;
        uint tithesShare = tithes * 2 / 10;

        owner.transfer(blessingShare);
        savior.transfer(tithesShare);

        owner = msg.sender;
        doomsday = block.timestamp + 1 weeks;
        blessings++;
    }
}

