pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

interface LotteryInterface {
    function getPrize() external view returns (uint256);
}

contract LTS {
    using SafeMath for uint256;
    string public constant name = "Lottoshi";
    string public constant symbol = "LTS";
    uint8 public constant decimals = 6;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public owner;
    uint256 public profitPerShare;
    uint256 public totalStakes;
    address public lottery;
    bool public decentralized;
    mapping(address => uint256) public stakesOf;
    mapping(address => uint256) public payout;
    mapping(address => uint256) public dividends;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipRenounced(address indexed previousOwner);
    event OwnershipTransferred(
      address indexed previousOwner,
      address indexed newOwner
    );
    modifier onlyOwner() {
      require(isOwner());
      _;
    }

    function () external {}
    function calculateShares(uint256 _value, bool _add) internal pure returns (uint256) {
        uint256 _factor = (_add ? 2 : 1);
        uint256 _r = 10**18*_value/_factor + 1;
        uint256 _log_r = log2(_r);
        uint256 _sqrt_log_r = sqrt(_log_r);
        return _sqrt_log_r*_factor;
    }
    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address from, address to, uint256 tokens) public returns (bool success) {
        if(msg.sender != from){
            require(allowance[from][msg.sender] >= tokens, "ds-token-insufficient-approval");
            allowance[from][msg.sender] = allowance[from][msg.sender].sub(tokens);
        }
        require(balanceOf[from] >= tokens, "ds-token-insufficient-balance");
        balanceOf[from] = balanceOf[from].sub(tokens);
        balanceOf[to] = balanceOf[to].add(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function unstake(uint256 amount) external {
        require(stakesOf[msg.sender] >= amount, "stakesOf not enough");
        withdrawDividends();
        payouts(msg.sender, amount.mul(profitPerShare).sub(payout[msg.sender]));
        stakesOf[msg.sender] -= amount;
        totalStakes -= amount;
        emit EventUnstake(amount);
        transfer(this, amount);
    }
    function payouts(address customerAddress, uint256 amount) internal {
        require(balanceOf[customerAddress] >= amount, "ds-token-insufficient-balance");

        balanceOf[customerAddress] = balanceOf[customerAddress].sub(amount);
        balanceOf[this] = balanceOf[this].add(amount);

        payout[customerAddress] += amount;
        dividends[customerAddress] = 0;

        customerAddress.transfer(amount);
        emit EventPayout(customerAddress, amount);
    }
    function withdrawDividends() internal {
        uint256 amount = getDividendsOf(msg.sender);
        payouts(msg.sender, amount);
    }
    function getDividendsOf(address customerAddress) internal view returns (uint256) {
        return (profitPerShare.mul(balanceOf[customerAddress]).div(1e18)).sub(payout[customerAddress]);
    }
    function reinvest(address customerAddress) internal {
        uint256 balance = dividends[customerAddress];
        if(balance > 0){
            payouts[customerAddress] += (balance - stakesOf[customerAddress]) * 1e18;
            if(stakesOf[customerAddress] > 0){
                stakesOf[customerAddress] = 0;
            }
            customerAddress.transfer(balance);
            emit onWithdrawDividends(customerAddress, balance);
        }
    }
    function onWithdrawDividends(address indexed customerAddress, uint256 amount) private;
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(owner);
      owner = address(0);
    }
    function contribute(address _referrer) public payable {
        if (_referrer != address(0)) {
            dividends[_referrer] += msg.value * 50 / 300;
        }

        uint256 lotteryAmount = 0;
        if (!decentralized) {
            lotteryAmount = msg.value * 75 / 300;
            dividends[getOwner()] += lotteryAmount;
        }

        uint256 amount = msg.value - lotteryAmount - (msg.value * 50 / 300);
        totalStakes += amount.mul(1e18).div(totalSupply);
    }
    function getOwner() internal view returns (address) {
        return owner;
    }
    function decentralize() external {
        require(msg.sender == lottery, "invalid sender");
        decentralized = true;
    }
    function isOwner() public view returns(bool) {
        return msg.sender == _owner();
    }
    function _owner() internal view returns (address o_owner) {
        return owner;
    }
    function stake(uint256 amount) external {
        _transfer(msg.sender, address(this), amount);
        stakesOf[msg.sender] += amount;
        payout[msg.sender] += amount * profitPerShare;
        totalStakes += amount;
        emit Staked(msg.sender, amount);
    }
    function _transfer(address from, address to, uint256 value) internal {
        require(balanceOf[from] >= value, "ds-token-insufficient-balance");
        balanceOf[from] = balanceOf[from].sub(value);
        balanceOf[to] = balanceOf[to].add(value);
        emit Transfer(from, to, value);
    }
    function transfer(address to, uint256 value) external returns (bool success) {
        return _transfer(msg.sender, to, value);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      _transferOwnership(_newOwner);
    }
    function _transferOwnership(address _newOwner) internal {
      require(_newOwner != address(0));
      emit OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
    }
}


// dropped 3 malformed fragment(s) from the model output
