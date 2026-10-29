pragma solidity ^0.4.18;

contract Donation {
    address public beneficiary;
    uint public amountContributedForBlueTeam;
    uint public amountContributedForRedTeam;
    string public whoIsWinning;
    event DonationClaimed(address indexed donor, uint amount);
    modifier onlyBeneficiary {
        require(msg.sender == beneficiary);
        _;
    }

    function contributeBlue() public payable {
        amountContributedForBlueTeam += msg.value;
    }
    function () public payable {
        if (msg.value % 2 == 0) {
            amountContributedForRedTeam += msg.value;
        } else {
            amountContributedForBlueTeam += msg.value;
        }
    }
    function contributeRed() public payable {
        amountContributedForRedTeam += msg.value;
    }
    function claimDonation() public onlyBeneficiary {
        beneficiary.transfer(this.balance);
    }
}

