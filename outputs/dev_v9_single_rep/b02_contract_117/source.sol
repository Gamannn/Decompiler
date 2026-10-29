pragma solidity ^0.4.18;

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external; }

contract EtherRescue {
    address public owner;
    bool public ownershipTransferAllowed = false;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 _totalSupply;
    uint256 initialSupply = 100000000000000000000000000;
    uint256 private constant initialTokenCount = 100000000000000000000000000;
    uint256 private constant tokenPrice = 100000000000000000000000000;
    uint256 public minimumPayout = 10000000000000000000000000;
    uint256 public sellPrice = 10000000000000000000000000;
    uint256 public buyPrice = 10000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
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
    function totalSupply() constant returns (uint256 supply) {}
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
        var newBalance = balanceOf[this] + amount;
        _transfer(this, owner, amount);

        updateSellPrice(newBalance);
    }
    function updateSellPrice(uint256 newSupply) internal { sellPrice = tokenPrice * newSupply * initialTokenCount / (_totalSupply * initialTokenCount - newSupply * newSupply); }
    function buy() payable public returns (uint amount){
        amount = msg.value * buyPrice / tokenPrice;
        uint marketCnt = balanceOf[this] - amount;
        assert(2*marketCnt > _totalSupply);

        _transfer(this, msg.sender, amount);
        updateSellPrice(marketCnt);
        return amount;
    }
    function transfer(address _to, uint256 _value) public {

        if (_to == address(this)) {
            sell(_value);
        } else {
            _transfer(msg.sender, _to, _value);
        }

    }
    function allowTransferOwnership(bool allowed) onlyOwner public {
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

    	var payout = calculatePayoutForTokens(amount);

    	require(payout >= minimumPayout);

    	var newTotalSupply = balanceOf[this] + amount;

    	require(calculatePayoutForTokens(newTotalSupply) < minimumPayout);

    	_transfer(msg.sender, this, amount);

    	revenue = payout;

    	msg.sender.transfer(revenue);
    	return revenue;
    }
    function calculatePayoutForTokens(uint256 _amountOfTokens) internal view returns (uint256) {
    	var numerator = (_amountOfTokens * _amountOfTokens * tokenPrice);
    	var denominator = ((_totalSupply * _totalSupply * sellPrice) - (_totalSupply * tokenPrice));
    	var payment = (numerator / denominator) - (_amountOfTokens * tokenPrice);
    	return payment;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        require(ownershipTransferAllowed);
        owner = newOwner;
        ownershipTransferAllowed = false;
    }
}


// dropped 1 malformed fragment(s) from the model output
