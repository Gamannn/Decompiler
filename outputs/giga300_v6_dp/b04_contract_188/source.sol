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

contract Decompiled {
    uint256;
    mapping(address => uint);
    uint256;
    uint256;
    uint256;
    uint256;
    address;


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
    	return price_;
    }
    function used(address _owner) view public returns (uint) { return balances[_owner]; }
    function () payable public {
        require(price > 0);
        require(msg.value == price);
        require(ERC20Interface(this).transfer(msg.sender, blockReward));
    }
}


// dropped 1 malformed fragment(s) from the model output
