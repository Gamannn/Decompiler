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
        savior.transfer(amount);
    }
    function ClaimBlessings() public onlySaviorOrOwner {

        require(now > doomsday);

        uint amount = blessings;
        blessings = 0;
        owner.transfer(amount);
    }
    function ExtendLife() external payable {

        require(msg.value >= 0.0000000001 ether);

        require(now <= doomsday);

        lifePoints += msg.value * 8 / 10;
        tithes += msg.value * 2 / 10;

        owner = msg.sender;
        doomsday = now + 1 days;

        lifePoints++;
    }
}

