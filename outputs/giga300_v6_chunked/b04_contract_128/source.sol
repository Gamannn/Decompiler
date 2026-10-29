pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Token {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public minted;
    uint256 public minReward;
    uint256 public fee;
    uint256 public reducer;
    address public owner;
    uint256 private constant MAX_UINT256 = 2**256 - 1;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public successesOf;
    mapping (address => uint256) public failsOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        return true;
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
        emit Transfer(_from, _to, _value);

        assert(balanceOf[_from] + balanceOf[_to] == previousBalances);
    }
    function withdrawEther() external onlyOwner {
        owner.transfer(balance);
        balance = 0;
    }
    function transfer(address _to, uint256 _value) external {
        _transfer(msg.sender, _to, _value);
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
    function () payable external {
        if (msg.value == fee) {
            uint256 reward = msg.value.mul(balanceOf[msg.sender]).div(minted).mul(1000).div(reducer);

            if (reward < 1 ether) {
                reward = 1 ether;
            } else if (reward > 255 ether) {
                reward = 255 ether;
            }

            uint256 amount = reward.sub(1 ether);

            if (balanceOf[address(this)] < amount) {
                amount = balanceOf[address(this)];
            }

            _transfer(address(this), msg.sender, amount);

            minted += amount;
            successesOf[msg.sender]++;

        } else {
            revert();
        }
    }
}

