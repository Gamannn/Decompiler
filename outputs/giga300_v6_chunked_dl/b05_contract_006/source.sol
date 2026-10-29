pragma solidity ^0.4.18;

contract DonationSplitter {
    address public beneficiary;
    uint public amountContributedForBlueTeam;
    uint public amountContributedForRedTeam;
    string public whoIsWinning;
    event Donation(address indexed sender, uint amount);
    modifier onlyBeneficiary {
        require(msg.sender == beneficiary);
        _;
    }

    function contributeBlue() public payable {
        amountContributedForBlueTeam += msg.value;
    }
    function () external payable {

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
        withdraw();
    }
    function withdraw() internal {
        beneficiary.transfer(this.balance);
    }
}

