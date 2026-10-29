pragma solidity ^0.4.18;

library Math { function sqrt(uint256 a0) internal pure returns (uint256) { return a0; } }

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract EtherToken {
    address public owner;
    bool public ownershipTransferAllowed = false;
    string public name = "Ether Token";
    string public symbol = "ETH";
    uint8 public decimals = 0;
    uint256 initialSupply = 100000000000000000000000000;
    uint256 public totalSupply;
    uint256 public minimumPayout;
    uint256 public sellPrice = 1 finney;
    uint256 public buyPrice = 1 finney;
    uint256 public totalBought;
    uint256 public totalSold;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        buy();
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function save(uint256 amount) public onlyOwner {
        require(amount >= minimumPayout);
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
    function restore(uint256 amount) onlyOwner public {

        balanceOf[this] += amount;
        _transfer(this, owner, amount);

        updatePrices(balanceOf[this]);
    }
    function updatePrices(uint256 newBalance) internal {
        totalSupply = newBalance;

        sellPrice = (uint256)(Math.sqrt((totalSupply * totalSupply) / (totalBought * totalBought) + ((minimumPayout * minimumPayout) / (sellPrice * sellPrice)))) - (minimumPayout / sellPrice);

        buyPrice = (uint256)(Math.sqrt((totalSupply * totalSupply) / (totalSold * totalSold) + ((minimumPayout * minimumPayout) / (buyPrice * buyPrice)))) - (minimumPayout / buyPrice);
    }
    function buy() payable returns (uint amount){
        amount = msg.value * buyPrice / initialSupply;
        require((balanceOf[this] - amount) * 2 > totalSold);

        _transfer(this, msg.sender, amount);
        _updateSupply(amount);
        return amount;
    }
    function _updateSupply(uint256 _addedSupply) internal {
        totalSupply += _addedSupply;
        totalBought = safeDiv(totalBought + (_addedSupply * buyPrice), sellPrice);
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        safeAssert(b > 0);
        uint256 c = a / b;
        safeAssert(a == b * c + a % b);
        return c;
    }
    function safeAssert(bool assertion) internal pure {
        if (!assertion) revert();
    }
    function transfer(address _to, uint256 _value) public {

        if (_to == address(this)) {
            sell(_value);
        } else {
            _transfer(msg.sender, _to, _value);
        }

    }
    function sell(uint amount) internal returns (uint revenue){

        require(amount < balanceOf[this]);
        revenue = amount * sellPrice;
        require(this.balance >= revenue);
        _transfer(msg.sender, this, amount);
        msg.sender.transfer(revenue);
        return revenue;
    }
    function allowTransferOwnership(bool _allow) onlyOwner public {
        ownershipTransferAllowed = _allow;
    }
    function approveAndCall(address _spender, uint256 _value, bytes _extraData)
        public
        returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);

        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, this, _extraData);
            return true;
        }
    }
    function calculateMarketValue(uint256 amount) internal constant returns (uint256 value) {

    	value = ((sellPrice * amount * amount) / (totalSupply * totalSupply)) +
    	((sellPrice * amount * totalSold) / totalSupply) -
    	((sellPrice * amount * amount) / totalSupply);

    	return value;
    }
    function calculateFees(uint256 amount) internal constant returns (uint256 fees) {

    	fees = ((buyPrice * amount * amount) / (totalSupply * totalSupply)) +
    	((buyPrice * amount * totalBought) / totalSupply) -
    	((buyPrice * amount * amount) / totalSupply);

    	return fees;
    }
    function _updateState(uint256 amount, uint256 fees) internal {

    totalSupply -= fees;

    totalSold += amount;

    totalBought -= amount;

    require(totalSupply != 0);

    sellPrice = ((totalSupply * sellPrice * totalSold) / ((totalSupply - fees) * (totalSold + amount))) +

    (((buyPrice * amount * totalSold) / totalSupply) - (fees * totalSold) / totalSupply);

    buyPrice = ((totalSupply * buyPrice * totalBought) / ((totalSupply - fees) * (totalBought - amount))) +

    (((sellPrice * amount * totalBought) / totalSupply) - (fees * totalBought) / totalSupply);
     }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        require(ownershipTransferAllowed);

        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}

