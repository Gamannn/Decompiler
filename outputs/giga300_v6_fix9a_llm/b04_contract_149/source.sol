pragma solidity ^0.4.18;

contract DonatorContract {
    address constant Donated_ = 0x7EC915B8D3Ffee3DeAAE5Aa90Def8AD826D2E110;
    string public DonatedBanner = "Donation received!";
    event DonationReceived(address indexed _from, uint _value);
    modifier OnlyDonator()
    {
        require(msg.sender == Donated_);
        _;
    }

    function Donate(string _banner)
    public
    payable
    OnlyDonator
    {
        emit DonationReceived(msg.sender, msg.value);
    }
    function DonatorSetBanner(string newbanner) external OnlyDonator
    {
        DonatedBanner = newbanner;
    }
    function Withdraw()
    public
    OnlyDonator
    {
        msg.sender.transfer(this.balance);
    }
    function DonatorInteract(string _message)
    public
    OnlyDonator
    {
        emit DonationReceived(msg.sender, 0);
    }
    function () payable external OnlyDonator
    {

    }
    function Donated() public view returns (address)
    {
    	return Donated_;
    }
}

