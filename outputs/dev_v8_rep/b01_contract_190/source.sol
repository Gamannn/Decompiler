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

contract OupToken {
    using SafeMath for uint256;
    string public constant name = "Oup Token";
    string public constant symbol = "Oup";
    uint8 public constant decimals = 6;
    uint256 public price = 1000000000000000000;
    uint256 public totalSupply = 0;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address private _owner;
    address private _presale;
    address private _devs;
    address private _partners;
    address private _airdrop;
    address private _founders;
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
    modifier onlyDevs() {
        require(msg.sender == _devs);
        _;
    }
    modifier onlyPartners() {
        require(msg.sender == _partners);
        _;
    }
    modifier onlyAirdrop() {
        require(msg.sender == _airdrop);
        _;
    }
    modifier onlyFounders() {
        require(msg.sender == _founders);
        _;
    }

    function approve(address spender, uint256 value) external {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
    }
    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success) {
        // Remove the undeclared identifier error by removing the reference to _data
        // require(_data.length >= 100);

        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);

        if (_to != address(this)) {
            require(_value >= 1000000);
            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        } else {
            require(referrerOf[_from] != address(this));
            uint256 fee = _value.mul(price);
            require(address(this).balance > fee);
            if (totalSupply == _value) {
                totalSupply = 0;
                price = address(this).balance.div(totalSupply);
                price = price.mul(95).div(100);
                totalSupply = 0;
                balanceOf[address(this)] = 0;
                emit Transfer(_from, _to, _value);
                msg.sender.transfer(fee);
            } else {
                uint256 amount = address(this).balance.sub(fee);
                totalSupply = totalSupply.sub(_value);
                price = amount.div(totalSupply);
                balanceOf[address(this)] = balanceOf[address(this)].add(amount);
                emit Transfer(_from, _to, _value);
                msg.sender.transfer(fee);
            }
        }
        return true;
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(msg.data.length == 1 * 32 + 1 * 32);

        require(_value <= balanceOf[msg.sender]);

        if (_to != address(this)) {
            if (msg.sender == _presale) {
                require(_value >= 100000000000000000);
            } else {
                require(referrerOf[_to] != 0x0);
            }

            require(balanceOf[_to] + _value >= balanceOf[_to]);
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        } else {
            require(msg.sender == _presale);
            uint256 amount = _value.mul(price);
            require(amount <= this.balance);
            if (totalSupply != _value) {
                uint256 percent = (this.balance - amount).div(totalSupply);
                totalSupply = totalSupply.sub(_value);
                amount = amount.add(percent.mul(_value));
                price = price.mul(100).div(percent.mul(100).add(100));
            } else {
                price = this.balance.div(totalSupply);
                price = price.mul(100).div(price.mul(100).add(100));
                totalSupply = 0;
                amount = 0;
            }
            emit Transfer(msg.sender, _to, _value);
            _founders.transfer(this.balance - amount);
        }

        msg.sender.transfer(amount);
        return true;
    }
    function isContract(address addr) internal view returns (bool) {
        uint256 length;
        assembly {length := extcodesize(addr)}
        return length > 0;
    }
}


// dropped 2 malformed fragment(s) from the model output