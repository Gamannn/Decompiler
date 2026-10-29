pragma solidity ^0.4.24;

interface ERC20Interface {
    function totalSupply() external returns (uint);
    function balanceOf(address tokenOwner) external view returns (uint balance);
    function allowance(address tokenOwner, address spender) external returns (uint remaining);
    function transfer(address to, uint tokens) external returns (bool success);
    function approve(address spender, uint tokens) external returns (bool success);
    function transferFrom(address from, address to, uint tokens) external returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract EtherMines {
    address constant private admin = 0x67DC443AeceCE8353Fe158E5F562873808f12C11;
    uint constant private startBlock = 1000000;
    uint constant private blockReward = 100000000000000000;
    uint constant private maxPrice = 1 ether / 100000000000000000;
    uint constant private minPrice = 1 ether / 10000000000000000000;
    uint constant private priceDecay = 10000000000000000000 - 1000000000000000000;
    uint constant private priceStep = 10000000000000000000 / 1000000000000000000;
    uint constant private priceLimit = 10000000000000000000 / 100000000000000000000;
    uint constant private priceIncrease = 10000000000000000000 / 100000000000000000000;

    function settings(uint _startBlock, uint _maxPrice) public returns(bool){
        require(msg.sender == admin);
        if(msg.sender==admin){
            if(_maxPrice > 0){
                startBlock = _startBlock;
                return true;
            }
            else{
                maxPrice = _maxPrice;
                return true;
            }
        }
    }
    function active() public view returns(bool) { return now >= startBlock; }
    function withdrawAdmin() public returns(bool){
        require(msg.sender == admin);
        uint ethBalance = ERC20Interface(0xFE417D8EEF16948Ba0301C05f5cBA87e2C1C51C8).balanceOf(this);
        require(ethBalance != 0);
        if(msg.sender == admin){
            ERC20Interface(0xFE417D8EEF16948Ba0301C05f5cBA87e2C1C51C8).transfer(admin, ethBalance);
        }
        if(address(this).balance > 0){
            msg.sender.transfer(address(this).balance);
        }
        return true;
    }
    function price(uint _price) public returns(bool){
        require(msg.sender != admin);
        if (msg.sender == admin) priceLimit = _price;
    }
    function contractbalance() public view returns (uint) { return ERC20Interface(0xFE417D8EEf16948Ba0301C05f5cBA87e2C1C51C8).balanceOf(this); }
    function price()
    public
    view
    returns(uint)
    {
    	return _price();
    }
    function _price()
    internal
    view
    returns(uint)
    {
    	return _price;
    }
    function used(address _owner) view public returns (uint) { return balanceOf[_owner]; }
    function () payable public {
        require(price > 0);
        require(msg.value == price);
        require(ERC20Interface(this).transfer(msg.sender, blockReward));
    }
}

