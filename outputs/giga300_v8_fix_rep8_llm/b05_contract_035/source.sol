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

contract AirDropToken {
    using SafeMath for uint256;
    address public owner;
    TokenERC20 public tokenRewardContract;
    uint256 public totalAirDropToken;
    address public collectorAddress;
    mapping (address => uint256) public balanceOf;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract TokenERC20 is AirDropToken {
    event Burn(address, uint256);
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => uint256) public balanceOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event AdditionalEvent(uint256 amount);
    event AirDropEvent(address indexed user, uint256 amount, uint256 source);

    constructor(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _totalSupply;
        balanceOf[msg.sender] = totalSupply;
        emit Transfer(address(0), msg.sender, totalSupply);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[_from] >= _value && allowance[_from][msg.sender] >= _value);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function modifyCollectorAddress(address newCollectorAddress) public onlyOwner returns (bool success){
        collectorAddress = newCollectorAddress;
        return true;
    }
    function burn(uint256 amount) public onlyOwner {
        require(amount > 0);
        totalAirDropToken = totalAirDropToken.sub(amount);
        emit Burn(msg.sender, amount);
    }
    function collectOtherTokens(address otherTokenAddress) public onlyOwner returns(bool success) {
        TokenERC20 otherToken = TokenERC20(otherTokenAddress);
        uint256 balance = otherToken.balanceOf(this);
        otherToken.transfer(collectorAddress, balance);
        return true;
    }
    function collectEtherBack() public onlyOwner {
        uint256 amount = address(this).balance;
        require(amount > 0);
        require(collectorAddress != address(0));
        collectorAddress.transfer(amount);
    }
    function getTokenBalance(TokenERC20 _tokenContract, address _owner) view public returns (uint256) {
        return _tokenContract.balanceOf(_owner);
    }
    function collectAirDropTokenBack(uint256 amount) public onlyOwner {
        require(totalAirDropToken > 0);
        require(collectorAddress != address(0));
        if(amount > 0){
            tokenRewardContract.transfer(collectorAddress, amount.mul(1 ether));
            emit Transfer(collectorAddress, msg.sender, amount);
        }else{
            tokenRewardContract.transfer(collectorAddress, totalAirDropToken.mul(1 ether));
            totalAirDropToken = 0;
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function additional(uint256 _additionalAmount) public onlyOwner {
        require(_additionalAmount > 0);
        totalAirDropToken = totalAirDropToken.add(_additionalAmount);
        emit AdditionalEvent(_additionalAmount);
    }
    function () external payable {
        require(totalAirDropToken > 0);
        require(balanceOf[msg.sender] == 0);
        uint256 airDropToken = getAirDropToken();
        require(airDropToken > 0);
        totalAirDropToken = totalAirDropToken.sub(airDropToken);
        balanceOf[msg.sender] = airDropToken;
        tokenRewardContract.transfer(msg.sender, airDropToken.mul(1 ether));
        emit AirDropEvent(msg.sender, airDropToken, 1);
    }
    function getAirDropToken() internal view returns (uint256) {
        if (totalAirDropToken < 1000000) {
            return 200;
        } else if (1000000 <= totalAirDropToken && totalAirDropToken < 5000000) {
            return 150;
        } else if (5000000 <= totalAirDropToken && totalAirDropToken < 20000000) {
            return 100;
        } else if (20000000 <= totalAirDropToken && totalAirDropToken < 50000000) {
            return 50;
        } else if (50000000 <= totalAirDropToken && totalAirDropToken < 100000000) {
            return 30;
        } else {
            return 0;
        }
    }
}
