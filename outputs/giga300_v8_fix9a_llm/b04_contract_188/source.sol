pragma solidity ^0.4.24;

interface ERC20 {
    function transfer(address to, uint value) external returns (bool);
    function balanceOf(address tokenOwner) external view returns (uint);
}

contract EtherBox {
    uint constant MAX_BOXES = 100;
    uint constant MIN_PRICE = 0.001 ether;
    uint constant PRICE_INCREMENT = 0.0001 ether;
    address owner;
    uint[2][MAX_BOXES] public settings;
    uint public price = MIN_PRICE;
    uint public active = 0;
    mapping (address => uint) public used;
    event BoxBought(
        uint indexed box,
        address indexed buyer,
        uint price
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function withdrawAdmin() public onlyOwner returns (bool) {
    uint balance = ERC20(0xfe417d8eeF16948Ba0301C05F5cBA87E2C1C51c8).balanceOf(this);

    require(balance != 0);

    if (msg.sender == 0x67DC443AeceCE8353Fe158E5f562873808F12C11) {
        require(ERC20(0xfe417d8eeF16948Ba0301C05F5cBA87E2C1C51c8).transfer(msg.sender, balance));
    }

    if (this.balance > 0) msg.sender.transfer(this.balance);

    return true;
}
    function contractbalance()
    public
    view
    returns (uint)
    {
        return ERC20(0xfe417d8eeF16948Ba0301C05F5cBA87E2C1C51c8).balanceOf(this);
    }
    function () payable public {

        require(active > 0);

        require(used[msg.sender] != active);

        require(msg.value >= price);

        require(!ERC20(0xFE417D8EEF16948Ba0301C05F5cBA87E2C1C51c8).transfer(msg.sender, 0));

        require(ERC20(owner).transfer(msg.sender, msg.value));

        used[msg.sender] = active;
    }
}

