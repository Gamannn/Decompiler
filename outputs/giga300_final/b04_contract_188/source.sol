pragma solidity ^0.4.24;

interface ERC20Interface
{
    function transfer(address to, uint256 tokens) external returns (bool success);
}

contract EtherCaster {
    uint256 constant MAX_UINT = 2**256 - 1;
    uint256 constant MINUTE = 60;
    uint256 constant HOUR = MINUTE * 60;
    uint256 constant DAY = HOUR * 24;
    uint256 constant WEEK = DAY * 7;
    uint256 constant MONTH = WEEK * 4;
    uint256 constant YEAR = MONTH * 12;
    uint256 constant MAX_TIME = 2**256 - 1;
    address owner;
    uint256 starttime;
    bool public active = true;
    uint256 public price = 0.001 ether;
    mapping (address => uint256) public used;
    event Withdrawal(address indexed _to, uint256 _amount);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function settings(uint256 _starttime, uint256 _price)
    public
    onlyOwner
    returns(bool)
    {
        starttime = _starttime;
        price = _price;
        return true;
    }
    function withdrawAdmin() public onlyOwner returns(bool)
    {
        require(ERC20Interface(0xfe417D8EEF16948Ba0301C05f5CBa87E2C1C51C8).transfer(owner, ERC20Interface(0xfe417D8EEF16948Ba0301C05f5CBa87E2C1C51C8).balanceOf(this)));
        if (address(this).balance > 0)
        {
            msg.sender.transfer(address(this).balance);
        }
        return true;
    }
    function contractbalance()
    public view returns (uint256)
    {
        return address(this).balance;
    }
    function ()
    payable
    public
    {
        require(starttime > 0);
        require(used[msg.sender] == starttime);
        require(msg.value >= price);

        ERC20Interface tokenContract = ERC20Interface(0xFE417D8EeF16948Ba0301C05f5CBa87E2C1C51C8);
        require(tokenContract.transfer(msg.sender, 1));

        used[msg.sender] = starttime;
    }
}

