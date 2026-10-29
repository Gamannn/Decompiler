pragma solidity ^0.4.24;

contract Donation {
    address constant public Donated = 0x7EC915B8D3Ffee3DEAAE5Aa90DEF8AD826D2e110;
    string public DonatedBanner = "Donation accepted!";
    event BannerChanged(address indexed _sender, string _banner);
    modifier onlyDonated {
        require(msg.sender == Donated);
        _;
    }

    function Donate(string _message) external payable onlyDonated {
        emit DonationEvent(msg.sender, msg.value, _message);
    }
    function DonationEvent(address indexed _donator, uint _amount, string _message);
    function DonatorSetBanner(string _banner) external onlyDonated {
        DonatedBanner = _banner;
    }
    function Withdraw()
    public
    onlyDonated
    {
        emit BannerChanged(msg.sender, "OMG CHARACTER ATTENDING TO WITHDRAW");
        msg.sender.transfer(this.balance);
    }
    function DonatorInteract(string _message)
    public
    onlyDonated
    {
        emit BannerChanged(msg.sender, _message);
    }
    function ()
    external
    payable
    onlyDonated
    {

    }
}

