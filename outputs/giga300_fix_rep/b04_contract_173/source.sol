pragma solidity ^0.4.24;

contract EternalLiberation {
    uint256 public doomsday;
    address owner;
    address public savior;
    uint256 public blessings;
    uint256 public tithes;
    uint256 public lifePoints;
    event BlessingClaimed(address indexed beneficiary, uint256 amount);
    modifier onlySaviorOrOwner {
        require(msg.sender == savior || msg.sender == owner);
        _;
    }

    function WithdrawTithes() external {

        uint256 tithesToSend = tithes;
        tithes = 0;
        owner.transfer(tithesToSend);

    }
    function ClaimBlessings()
    public
    onlySaviorOrOwner
    {
        require(block.timestamp > doomsday);

        uint256 tempBlessings = blessings;
        blessings = 0;
        savior.transfer(tempBlessings);
    }
    function ExtendLife() payable public {

        require(msg.value >= 10 finney);

        require(block.timestamp <= doomsday);

        blessings += msg.value * 8 / 10;
        tithes += msg.value * 2 / 10;
        savior = msg.sender;
        doomsday = block.timestamp + 1 days;
        lifePoints += 1;
    }
}

