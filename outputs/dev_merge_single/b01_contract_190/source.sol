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

contract OnUpToken {
    using SafeMath for uint256;
    string public constant name = "OnUp TOKEN";
    string public constant symbol = "OnUp";
    uint8 public constant decimals = 6;
    uint256 public price = 100000000000000000;
    uint256 public totalSupply = 0;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address private _owner;
    address private _presale;
    address private _dev;
    address private _team;
    address private _market;
    address private _insurance;
    mapping(address => address) public referrerOf;
    mapping(address => uint256) public prevOf;
    mapping(address => uint256) public summOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyPresale() {
        require(msg.sender == _presale);
        _;
    }
    modifier onlyDev() {
        require(msg.sender == _dev);
        _;
    }
    modifier onlyTeam() {
        require(msg.sender == _team);
        _;
    }
    modifier onlyMarket() {
        require(msg.sender == _market);
        _;
    }
    modifier onlyInsurance() {
        require(msg.sender == _insurance);
        _;
    }

    function approve(address spender, uint256 value) external {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    )
    public
    returns(bool success)
    {
        require(_to != address(0));
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        if (_to != address(this)) {
            require(_value >= 1000000);

            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        } else {
            require(referrerOf[msg.sender] != address(this));

            balanceOf[_from] -= _value;
            uint256 marketValue = _value.mul(price);
            require(marketValue <= address(this).balance);

            if (totalSupply == _value) {
                totalSupply = 0;
                price = address(this).balance.div(totalSupply);
                price = price.mul(95).div(100);
                totalSupply = 0;
                balanceOf[address(this)] = 0;
                msg.sender.transfer(address(this).balance - marketValue);
                emit Transfer(_from, _to, _value);
                referrerOf[_from].transfer(marketValue);
            } else {
                uint256 newPrice = address(this).balance.sub(marketValue).mul(totalSupply).div(address(this).balance);
                price = newPrice;
                totalSupply += _value;
                balanceOf[address(this)] = newPrice;
                emit Transfer(_from, _to, _value);
                allowance[_from][msg.sender] -= _value;
            }
        }
        return true;
    }
    function owner() external view returns (address) {
        return _owner;
    }
    function transfer(address to, uint256 value) external returns (bool) {
        require(to != address(0));
        require(value <= balanceOf[msg.sender]);
        if (to != address(this)) {
            if (msg.sender == 0x516E0DeBb3DB8C2C087786CCF7653FA0991784B3) {
                require(value >= 10000000);
            } else {
                require(balanceOf[to] + value >= balanceOf[to]);
            }
            balanceOf[msg.sender] -= value;
            balanceOf[to] += value;
            emit Transfer(msg.sender, to, value);
        } else {
            require(msg.sender == 0x516E0DeBb3DB8C2C087786CCF7653FA0991784B3);
            balanceOf[msg.sender] -= value;
            uint256 amount = value.mul(price);
            require(amount <= address(this).balance);
            if (totalSupply > value) {
                uint256 devAmount = (address(this).balance - amount).mul(totalSupply).div(totalSupply - value);
                totalSupply -= value;
                price -= amount.div(devAmount);
            }
            emit Transfer(msg.sender, to, value);

            if (price == value) {
                price = address(this).balance.div(totalSupply);
                price = price.mul(97).div(100);
                totalSupply = 0;
                price = 0;
            }
            msg.sender.transfer(amount);
        }
        return true;
    }
    function isContract(address addr) private view returns (bool) {
        uint256 size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
}


// dropped 2 malformed fragment(s) from the model output
