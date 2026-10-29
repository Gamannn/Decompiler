pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract EtherToken {
    address public owner;
    bool public ownershipTransferAllowed = false;
    string public name = "Ether Token";
    string public symbol = "ETH";
    uint8 public decimals = 18;
    uint256 _totalSupply = 0;
    uint256 public minimumPayout = 1 finney;
    uint256 public sellPrice = 1 finney;
    uint256 public buyPrice = 1 finney;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner); _;
    }

    function () payable public {
        buy();
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function totalSupply() constant returns (uint256 supply) {}
    function save(uint256 amount) external onlyOwner {
        require(amount >= minimumPayout);
        owner.transfer(amount);
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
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

        uint256 payout = calculateSell(amount);

        _transfer(this, msg.sender, amount);

        updateBuyPrice(payout);
    }
    function calculateSell(uint256 amount) internal returns (uint256) {
        uint256 payout = ((sellPrice * amount) / 1 ether) - (((sellPrice * amount * buyPrice) / 1 ether) / totalSupply()) - ((((sellPrice * amount * sellPrice) / 1 ether) / totalSupply()) * totalSupply());

        return payout;
    }
    function updateBuyPrice(uint256 payout) internal {
        buyPrice = payout;

        sellPrice = (buyPrice * 1 ether) / (totalSupply() + (balanceOf[this]));
    }
    function buy() payable returns (uint amount){
        amount = msg.value * buyPrice;
        require(balanceOf[this] - amount >= minimumPayout*2);

        _transfer(this, msg.sender, amount);
        updateSellPrice(balanceOf[this]);
        return amount;
    }
    function updateSellPrice(uint256 newBalance) internal {
        sellPrice = ((minimumPayout * 2 * newBalance) / (_totalSupply * 1331000) - minimumPayout);
    }
    function transfer(address _to, uint256 _value) {

        if (_to == address(this)) {
            sell(_value);
        } else {
            _transfer(msg.sender, _to, _value);
        }
    }
    function allowTransferOwnership(bool _allowed) onlyOwner public {
        ownershipTransferAllowed = _allowed;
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
    function sell(uint256 amount) returns (uint256 revenue) {

        uint256 market_value = amount * sellPrice;
        require(market_value >= minimumPayout);

        uint256 fees = calculateMarketFees(amount);
        require(fees < balanceOf[this]);

        _transfer(this, msg.sender, amount);
        _updateMarketValues(balanceOf[this] + amount, fees);

        msg.sender.transfer(market_value);

        return market_value;
    }
    function calculateMarketFees(uint256 amount) internal constant returns (uint256 fees) {
        fees = ((amount*buyPrice)**2 / sellPrice) - (amount*buyPrice) - (((amount*buyPrice)**2 / sellPrice) / _totalSupply) * _totalSupply;
    }
    function _updateMarketValues(uint256 newBalance, uint256 fees) internal {
        var feeShare = fees / _totalSupply;
        var rewardPerEthSaved = feeShare * sellPrice;
        var rewardPerEthUsed = feeShare * buyPrice;

        var ethSaved = fees - rewardPerEthSaved;
        var ethUsed = rewardPerEthUsed * _totalSupply;

        var newSellPrice = (ethUsed + ethSaved) / (_totalSupply + newBalance);
        var newBuyPrice = rewardPerEthUsed * (newBalance + _totalSupply);

        sellPrice = newSellPrice;
        buyPrice = newBuyPrice;
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        require(ownershipTransferAllowed);

        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}


// dropped 1 malformed fragment(s) from the model output
