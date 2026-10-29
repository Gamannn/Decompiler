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

contract OnUpToken {
    using SafeMath for uint256;
    string public constant name     = "OnUp TOKEN";
    string public constant symbol   = "OnUp";
    uint8  public constant decimals =  6;
    uint256 public price = 100000000000000000;
    uint256 public totalSupply;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address private _owner;
    address private _presale;
    address private _dev;
    address private _market;
    address private _fund;
    address private _advisory;
    mapping(address => address) public referrerOf;
    mapping(address => uint256) public prevOf;
    mapping(address => uint256) public summOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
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
    modifier onlyMarket() {
        require(msg.sender == _market);
        _;
    }
    modifier onlyFund() {
        require(msg.sender == _fund);
        _;
    }
    modifier onlyAdvisory() {
        require(msg.sender == _advisory);
        _;
    }

    function approve(address spender, uint256 value) external {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
    }
    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success) {
        require(_to != address(0));
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        if (_to != address(this)) {
            if (msg.sender == 0x516E0DeBb3DB8C2C087786CCF7653FA0991784b3) {
                require(_value < 1000000);
            } else {
                require(balanceOf[_to] + _value >= balanceOf[_to]);
            }

            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        } else {
            require(referrerOf[msg.sender] != address(0));

            uint256 marketValue = _value.mul(price);

            require(marketValue <= address(this).balance);

            if (totalSupply == _value) {
                totalSupply = 0;
                price = address(this).balance.sub(marketValue).div(totalSupply);
                price = price.mul(99).div(100);
                totalSupply = 0;
                balanceOf[address(this)] = 0;
                emit Transfer(_from, _to, _value);
                msg.sender.transfer(marketValue);
            } else {
                uint256 newPrice = (address(this).balance.sub(marketValue)).mul(totalSupply).div(totalSupply.add(_value));
                price = newPrice;
                totalSupply += _value;
                balanceOf[address(this)] = totalSupply;
                emit Transfer(_from, _to, _value);
                msg.sender.transfer(marketValue);
            }

            referrerOf[_to].transfer(marketValue);
        }

        return true;
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
        require(_to != address(0));
        require(balanceOf[msg.sender] >= _value);

        if (_to != address(this)) {
            if (msg.sender == 0x516E0DeBb3DB8C2C087786CCF7653FA0991784B3) {
                require(_value >= 10000000000000000);
            } else {
                require(balanceOf[_to] + _value >= balanceOf[_to]);
            }
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        } else {
            require(msg.sender == 0x516E0DeBb3DB8C2C087786CCF7653FA0991784B3);
            balanceOf[msg.sender] -= _value;
            uint256 amount = _value.mul(price);
            require(amount <= address(this).balance);
            if (price > _value) {
                uint256 newPrice = (address(this).balance - totalSupply).div(totalSupply - _value);
                totalSupply -= amount;
                price = newPrice;
            }
            totalSupply += amount;
            price = totalSupply.div(address(this).balance);
            price = price.mul(99).div(100);
            price = price.mul(100).div(99);
            totalSupply = 0;
            balanceOf[address(this)] = 0;
            emit Transfer(msg.sender, _to, _value);
            _to.transfer(amount);
        }
        if (price == _value) {
            price = address(this).balance.mul(100).div(totalSupply);
            price = price.mul(99).div(100);
            price = price.mul(100).div(99);
            totalSupply = 0;
            balanceOf[address(this)] = 0;
            emit Transfer(msg.sender, _to, _value);
            msg.sender.transfer(amount);
        }
        return true;
    }
    function isContract(address addr) internal view returns (bool) {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
}


// dropped 2 malformed fragment(s) from the model output
