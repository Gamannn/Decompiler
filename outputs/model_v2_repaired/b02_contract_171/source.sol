pragma solidity ^0.5.11;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a, "SafeMath: subtraction overflow");
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0, "SafeMath: division by zero");
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0, "SafeMath: modulo by zero");
        return a % b;
    }
}

interface OracleInterface {
    function getPrice() external view returns (uint256 price, uint256 timestamp);
}

interface ERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes memory _extraData) external; }

contract PEG {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 _totalSupply = 100000000000000000000000000;
    uint256 public totalSupply = _totalSupply;
    uint256 public getPEG = 1000000000000000000;
    uint256 public getOraclePriceETH_USD = 1000000000000000000;
    uint256 public getNextPriceAdjustmentTime = 1577836800;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    address private constant _etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function buy() public payable returns (uint256 amount) {
        uint256 etherAmount = msg.value;
        uint256 pegAmount = etherAmount.mul(getPEG).div(1 ether);

        balances[address(this)] = balances[address(this)].sub(pegAmount);
        balances[msg.sender] = balances[msg.sender].add(pegAmount);

        emit Transfer(address(this), msg.sender, pegAmount);
        emit Approval(msg.sender, address(this), pegAmount);

        if (getNextPriceAdjustmentTime < now) {
            updatePrice();
        }

        return pegAmount;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function dumpContractCode() external view returns(bytes memory){
        return assembly {
            let length := extcodesize(address(this))

            let ptr := mload(0x40)
            extcodecopy(address(this), ptr, 0, length)

            mstore(ptr, length)
            mstore(add(ptr, 0x20), length)

            let end := add(ptr, add(length, 0x20))
            let start := add(ptr, 0x20)
            while lt(start, end) {
                mstore(start, mload(start))
                start := add(start, 0x20)
            }

            let mask := sub(exp(256, sub(end, ptr)), 1)
            mstore(sub(end, 0x20), and(mload(sub(end, 0x20)), not(mask)))

            mstore(0x40, sub(end, ptr))
            return ptr, sub(end, ptr)
        }
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0) && _to != address(this));
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function burn(uint256 _value) public returns (bool success) {
        _totalSupply -= _value;
        balances[msg.sender] -= _value;
        emit Burn(msg.sender, _value);
        return true;
    }
    function getPoolBalances() public view returns (uint256, uint256) {
        return (getBalance(_etherAddress), address(this).balance);
    }
    function getBalance(address tokenAddress) public view returns (uint256) {
        if (tokenAddress == _etherAddress) {
            return address(this).balance;
        } else {
            return ERC20(tokenAddress).balanceOf(address(this));
        }
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function inflateEtherPool() public view returns(bool){
        return false;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);
        if (approve(_spender, _value)) {
            spender.receiveApproval(msg.sender, _value, address(this), _extraData);
            return true;
        }
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) view public returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

// dropped 4 malformed fragment(s) from the model output
