pragma solidity ^0.5.11;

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

contract TokenERC20 {
    using SafeMath for uint256;
    address private _owner;
    address private _newOwner;
    uint256 public totalSupply;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 constant public rate = 10**18;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }

    function approve(address spender, uint256 value) external returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address from, address to, uint256 value) external returns (bool success) {
        require(value <= balanceOf[from]);
        require(value <= allowance[from][msg.sender]);
        require(value > 0);
        require(balanceOf[to] + value > balanceOf[to]);

        balanceOf[from] -= value;
        allowance[from][msg.sender] -= value;
        balanceOf[to] += value;
        emit Transfer(from, to, value);
        return true;
    }
    function acceptOwnership() public {
        if (msg.sender == _newOwner) {
            _owner = _newOwner;
        }
    }
    function changeOwner(address newOwner) external onlyOwner {
        _newOwner = newOwner;
    }
    function transfer(address to, uint256 value) external returns (bool success) {
        require(value <= balanceOf[msg.sender] && value > 0 && balanceOf[to] + value > balanceOf[to]);
        balanceOf[msg.sender] -= value;
        balanceOf[to] += value;
        emit Transfer(msg.sender, to, value);
        return true;
    }
    function sell(uint256 amount) external returns(bool success){
        require(amount > 0 && amount <= balanceOf[msg.sender] && amount*block.number <= address(this).balance);
        balanceOf[msg.sender] -= amount;
        totalSupply -= amount;
        uint256 weiAmount = amount*block.number/100;
        msg.sender.transfer(amount*block.number - weiAmount);
        _owner.transfer(weiAmount);
        return true;
    }
    function () payable external {
        totalSupply += msg.value/rate;
        balanceOf[msg.sender] += msg.value/rate;
    }
}

