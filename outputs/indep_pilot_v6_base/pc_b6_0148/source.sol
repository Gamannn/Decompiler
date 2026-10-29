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

interface IERC20 {
    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Lottoship {
    event Stake(address, uint256);
    event Unstake(address, uint256);
    event OwnershipTransferred(address, uint256);
    using SafeMath for uint256;
    string constant public name = "Lottoshia";
    string constant public symbol = "LTS";
    uint8 constant public decimals = 6;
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
    event Invest(address indexed user, uint256 amount);
    event Withdraw(address indexed user, uint256 amount);
    event Lottery(address indexed user, uint256 amount);
    modifier onlyOwner() {
        require(isOwner());
        _;
    }

    function () external payable {}
    function approve(address spender, uint256 value) external returns (bool) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address from, address to, uint256 tokens) public returns (bool success) {
        if(msg.sender != from){
            require(allowance[from][msg.sender] >= tokens, "ds-token-insufficient-approrved");
            allowance[from][msg.sender] -= tokens;
        }
        require(balanceOf[to] >= tokens, "ds-token-insufficient-balance");
        balanceOf[to] += tokens;
        balanceOf[from] -= tokens;
        emit Transfer(from, to, tokens);
        return true;
    }
    function unstake(uint256 _amount) external {
        require(stakesOf[msg.sender] >= _amount, "stakesOf not enough");
        withdraw();
        payouts(msg.sender, _amount.mul(profitPerShare).sub(dividends[msg.sender]));
        totalStakes -= _amount;
        emit Unstake(msg.sender, _amount);
    }
    function withdraw() private {
        payouts(msg.sender, dividendOf(msg.sender));
    }
    function payouts(address _to, uint256 _value) private {
        require(_value <= balanceOf[_to], "ds-token-insufficient-balance");

        dividends[_to] = dividends[_to].add(_value);
        balanceOf[_to] = balanceOf[_to].sub(_value);

        emit Transfer(_to, address(0), _value);
    }
    function withdrawDividends() external {
        withdraw(msg.sender);
    }
    function withdraw(address user) internal {
        uint256 _dividendOf = dividendOf(user);
        if (_dividendOf > 0) {
            uint256 _payout = payouts(user).sub(dividends[user]);
            dividends[user] = _payout.add(_dividendOf);
            if (dividends[user] > 0) {
                dividends[user] = 0;
            }
            user.transfer(_dividendOf);
            emit Withdraw(user, _dividendOf);
        }
    }
    function renounceOwnership() public onlyOwner {
        emit OwnershipTransferred(owner, address(0));
        owner = address(0);
    }
    function contribute(address _to) payable external {
        uint256 _dividends = msg.value.mul(50).div(10000);
        uint256 _lottery = msg.value.mul(75).div(10000);
        if (_to != address(0)) {
            dividends[_to] += _dividends;
        }
        if (!decentralized) {
            dividends[owner] += _lottery;
        }
        uint256 _taxedValue = msg.value.sub(_dividends).sub(_lottery);
        totalStakes = totalStakes.add(_taxedValue.mul(1e18).div(totalSupply));
    }
    function decentralize() external {
        require(msg.sender == lottery, "invalid sender");
        decentralized = true;
    }
    function isOwner() public view returns(bool) {
        return msg.sender == owner;
    }
    function dividendOf(address _owner) public view returns (uint256) {
        return dividends[_owner] + ((int256) (profitPerShare.mul(balanceOf[_owner])) - int256(payout[_owner])) / 1e18;
    }
    function stake(uint256 _amount) external {
        _transfer(msg.sender, address(this), _amount);
        stakesOf[msg.sender] += _amount;
        dividends[msg.sender] += _amount.mul(profitPerShare);
        totalStakes += _amount;
        emit Stake(msg.sender, _amount);
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        require(balanceOf[_from] >= _value, "ds-token-transfer-insufficient-balance");
        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(_from, _to, _value);
    }
    function transfer(address to, uint256 value) external returns (bool success) {
        return _transfer(msg.sender, to, value);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        _transferOwnership(newOwner);
    }
    function _transferOwnership(address newOwner) internal {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}


// dropped 2 malformed fragment(s) from the model output
