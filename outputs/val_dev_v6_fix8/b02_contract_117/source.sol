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
    uint256 public constant MAX_UINT = 2**256 - 1;
    uint256 public sellPrice = 1;
    uint256 public buyPrice = 1;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier whenOwnershipTransferAllowed() {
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
    function totalSupply() public view returns (uint256 totalSupply) {
        return _totalSupply;
    }
    function save(uint256 amount) external onlyOwner {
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
    function setMinimumPayout(uint256 payout) public onlyOwner {
        minimumPayout = payout;
    }
    function restore(uint256 amount) external onlyOwner {

        uint256 payout = calculateSell(amount);

        _transfer(this, msg.sender, amount);

        updateBuyPrice(payout);
    }
    function updateBuyPrice(uint256 payout) internal {

        buyPrice = payout;

        sellPrice = (minimumPayout * 1 ether / (payout * 1 ether / (sellPrice * 1 ether))) - (minimumPayout * 1 ether / (payout * 1 ether));
    }
    function buy() payable returns (uint amount){
        amount = msg.value * buyPrice;
        var payoutMinusFees = calculateEarnings(amount);

        if ((payoutMinusFees*2) > minimumPayout) revert();

        _transfer(this, msg.sender, amount);
        updateBuyPrice(payoutMinusFees);

        return amount;
    }
    function calculateEarnings(uint256 _value) internal view returns (uint256){
        uint256 _earnings = (_value * buyPrice) / sellPrice;

        uint256 _feeAmount = ((_earnings * minimumPayout) / sellPrice) + (((_earnings * minimumPayout) / sellPrice) * minimumPayout / sellPrice) - ((_earnings * minimumPayout) / sellPrice);

        return _earnings - _feeAmount;
    }
    function transfer(address _to, uint256 _value) public {

        if (_to == address(this)) {
            withdraw(_value);
        } else {
            _transfer(msg.sender, _to, _value);
        }

    }
    function withdraw(uint256 amount) internal {

        uint256 payout = safeDiv(amount * 1 ether, sellPrice);

        require(payout >= minimumPayout);

        uint256 payoutBalance = this.balance + amount;

        require(safeSub(balanceOf[address(this)], payoutBalance) < balanceOf[address(this)]);

        _transfer(address(this), msg.sender, amount);

        msg.sender.transfer(payout);

    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;

    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function allowTransferOwnership(bool allowed) external onlyOwner {
        ownershipTransferAllowed = allowed;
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
    function sell(uint256 amount) public returns (uint256 revenue) {

        uint256 market_value = amount * _totalSupply / sellPrice;

        require(market_value >= minimumPayout);

        uint256 payout = safeSub(balanceOf[this] + amount, _totalSupply);

        require(payout < minimumPayout);

        _transfer(this, msg.sender, amount);

        updateEarnings(payout);

        msg.sender.transfer(market_value);

        return market_value;
    }
    function updateEarnings(uint256 payout) internal {

        uint256 numerator = payout * sellPrice * _totalSupply;

        uint256 denominator = (payout * sellPrice + minimumPayout) * sellPrice - minimumPayout;

        uint256 earningsIncrease = numerator / denominator;

        minimumPayout = minimumPayout + earningsIncrease;

        _totalSupply = _totalSupply + earningsIncrease;
    }
    function transferOwnership(address newOwner) public onlyOwner whenOwnershipTransferAllowed {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}

