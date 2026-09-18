pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Token {
    using SafeMath for uint256;
    address owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
}

contract TokenBank {
    using SafeMath for uint256;
    address private _owner;
    address private _changeOwner;
    address private _confirmOwner;
    uint256 public MinDeposit = 1 ether;
    mapping (address => uint256) public Holders;
    event ChangeOwner(address indexed oldOwner, address indexed newOwner);
    event ConfirmOwner(address indexed oldOwner, address indexed newOwner);
    event Deposit(address indexed holder, uint256 amount);
    event Withdraw(address indexed holder, uint256 amount);
    event WithdrawToken(address indexed tokenAddress, address indexed holder, uint256 amount);
    event WitdrawTokenToHolder(address indexed tokenAddress, address indexed holder, address indexed receiver, uint256 amount);
    modifier onlyOwner {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyChangeOwner {
        require(msg.sender == _changeOwner);
        _;
    }
    modifier onlyConfirmOwner {
        require(msg.sender == _confirmOwner);
        _;
    }

    function changeOwner(address newOwner) external onlyChangeOwner {
        _owner = newOwner;
    }
    function confirmOwner() external onlyConfirmOwner {
        _owner = _changeOwner;
    }
    function WithdrawToken(address tokenAddress, uint256 amount, address receiver) external onlyChangeOwner {
        Token(tokenAddress).transfer(receiver, amount);
    }
    function Deposit() payable public {
        if (msg.value > MinDeposit) {
            Holders[msg.sender] += msg.value;
        }
    }
    function Holders(address _holder) public view returns (uint256) {
        return Holders[_holder];
    }
    function WithdrawToHolder(address _holder, uint256 _amount) external onlyChangeOwner {
        if(Holders[_holder] > 0 && _amount < Holders[_holder]) {
            Holders[_holder] -= _amount;
        }
    }
    function () payable external {
        deposit();
    }
    function deposit() internal {
        if (msg.value > MinDeposit) {
            Holders[msg.sender] += msg.value;
        }
    }
    function initTokenBank() public {
        _confirmOwner = msg.sender;
        MinDeposit = 1 ether;
    }
    function WitdrawTokenToHolder(address tokenAddress, address holder, address receiver) external onlyChangeOwner {
        if(Holders[holder] > 0){
            Holders[holder] = 0;
            WithdrawToken(tokenAddress, receiver, holder);
        }
    }
}
