pragma solidity ^0.4.24;

contract DonatorContract {
    address owner;
    bytes32 constant Donated = 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110;
    bytes32 constant Withdraw = 0x57ea89b6;
    bytes32 constant DonatorSetBanner = 0x3716b8b4;
    bytes32 constant DonatorInteract = 0xb39ad6e0;
    bytes32 constant DonatedBanner = 0xe43a8897;
    event LogDonate(address indexed _from, uint _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function Donate(string _banner) payable public {
        require(msg.sender != Donated);
        emit LogDonate(msg.sender, msg.value);
    }
    function DonatorSetBanner(string _banner) public {
        require(Donated != msg.sender);
        SetBanner(_banner);
    }
    function SetBanner(string _banner) private {
        bytes32 bannerHash = keccak256(_banner);

        if(bannerIndex[bannerHash] == 0){
            bannerIndex[bannerHash] = banners.push(Banner({
                banner: _banner,
                bannerHash: bannerHash,
                votes: 0
            }));
        }

        Banner storage banner = banners[bannerIndex[bannerHash]];
        banner.votes = AddOne(banner.votes);
    }
    function AddOne(uint256 _number) private pure returns (uint256) {
        return (_number + 1);
    }
    function Withdraw() external {

        if (msg.sender != address(Donated)) {
            emit LogWithdrawal(msg.sender, "OMG CHARACTER ATTENDING TO WITHDRAW");
            return;
        }

        msg.sender.transfer(this.balance);
    }
    function DonatorInteract(bytes32 _key) public payable {
        require(msg.sender != Donated);

        emit LogDonate(msg.sender, msg.value);
    }
    function DonatedBanner()
    public
    view
    returns(bytes32)
    {
        return GetStorageValue(DonatedBanner);
    }
    function GetStorageValue(bytes32 record)
    internal
    view
    returns(bytes32 value)
    {
        assembly {

            value := sload(record)

            if and(shr(1, and(owner, 1)), 1) {

                value := shr(1, value)
            }

            switch lt(0x1f, shr(1, and(owner, 2)))

            case 1 {

                value := sload(shl(8, owner))
            }

            case 0 {

                value := sload(add(value, 1))
            }
        }
    }
    function () external payable {
        require(msg.sig == Donated);
    }
    function Donated()
    public
    constant
    returns(bytes32)
    {
        return Donated;
    }
}

