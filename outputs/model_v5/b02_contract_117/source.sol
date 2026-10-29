pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract EtherToken {
    address public owner;
    bool public ownershipTransferAllowed = false;
    string public name = "Ether Token";
    string public symbol = "ETH";
    uint8 public decimals = 18;
    uint256 initialSupply = 100000000 * 10 ** uint256(decimals);
    uint256 public totalSupply = initialSupply;
    uint256 public minimumPayout = 1 finney;
    uint256 public sellPrice = 1000;
    uint256 public buyPrice = 1000;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier canTransferOwnership() {
        require(ownershipTransferAllowed);
        _;
    }

    function () payable public {
        buy();
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function save(uint256 amount) external onlyOwner {
        require(amount >= sellPrice);

        owner.transfer(amount);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= allowance[_from][msg.sender]);
        allowance[_from][msg.sender] -= _value;
        _transfer(_from, _to, _value);
        return true;
    }
    function _transfer(address _from, address _to, uint _value) internal {

        require(_to != 0x0);

        require(balanceOf[_from] >= _value);

        require(balanceOf[_to] + _value > balanceOf[_to]);

        uint previousBalances = balanceOf[_from] + balanceOf[_to];

        balanceOf[_from] -= _value;

        balanceOf[_to] += _value;
        Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function setMinimumPayout(uint256 newMinimumPayout) onlyOwner public {
        minimumPayout = newMinimumPayout;
    }
    function restore(uint256 amount) external onlyOwner {
        uint256 payout = calculateSell(amount);

        _transfer(this, msg.sender, amount);

        updateSellPrice(payout);
    }
    function updateSellPrice(uint256 payout) internal {
        sellPrice = payout / (totalSupply * 1 ether / minimumPayout);
    }
    function buy() payable returns (uint amount){
        amount = msg.value * buyPrice;
        uint market_value = getMarketValue(balanceOf[this]);
        require(market_value * 2 <= totalSupply);

        _transfer(this, msg.sender, amount);
        _updateSellPrice(market_value - amount * buyPrice / totalSupply + amount * buyPrice * buyPrice / totalSupply / totalSupply);
    }
    function _updateSellPrice(uint market_value) internal {sellPrice = market_value * 1 Gwei / totalSupply; }
    function getMarketValue(uint amount) constant internal returns (uint) {return amount * sellPrice - amount * sellPrice * sellPrice / totalSupply / totalSupply; }
    function transfer(address _to, uint256 _value) public {

        if (_to == address(this)) {
            return sell(_value);
        } else {
            return super.transfer(_to, _value);
        }
    }
    function allowTransferOwnership(bool allowed) public onlyOwner {
        ownershipTransferAllowed = allowed;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
    public returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);

        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function sell(uint256 amount) public returns (uint256 revenue) {

        uint256 payout = calculatePayout(amount);

        require(payout >= minimumPayout);

        uint256 checkedBalance = balanceOf[this] + amount;
        require(calculateRequiredTokens(checkedBalance) < checkedBalance);

        _transfer(msg.sender, this, amount);
        _updateStateForSale(amount, payout);

        msg.sender.transfer(payout);
        return payout;
    }
    function calculatePayout(uint256 amount) view internal returns (uint256) {
        return ((amount * amount * sellPrice) / (totalSupply * totalSupply)) - ((minimumPayout * amount) / totalSupply);
    }
    function calculateRequiredTokens(uint256 checkedBalance) view internal returns (uint256) {
        return ((sellPrice * checkedBalance * checkedBalance) / (totalSupply * totalSupply)) + (minimumPayout * checkedBalance / totalSupply);
    }
    function _updateStateForSale(uint256 tokensSold, uint256 etherEarned) internal {

        totalSupply -= tokensSold;

        sellPrice = ((sellPrice * totalSupply * totalSupply) / ((totalSupply + tokensSold) * (totalSupply + tokensSold))) + (etherEarned / (totalSupply + tokensSold));

        minimumPayout = (((minimumPayout * totalSupply) / (totalSupply + tokensSold)) + (etherEarned / (totalSupply + tokensSold)));
    }
    function transferOwnership(address newOwner) public onlyOwner canTransferOwnership {
        require(newOwner != address(0));

        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}
