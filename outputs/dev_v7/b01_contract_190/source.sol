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
    string constant public name = "OnUp TOKEN";
    string constant public symbol = "OnUp";
    uint8 constant public decimals = 6;
    uint256 public price = 1000000000000000000;
    uint256 public totalSupply = 0;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address constant internal _owner = 0x0000000000000000000000000000000000000000;
    address constant internal _referrer = 0x0000000000000000000000000000000000000000;
    address constant internal _prev = 0x0000000000000000000000000000000000000000;
    address constant internal _sum = 0x0000000000000000000000000000000000000000;
    address constant internal _price = 0x0000000000000000000000000000000000000000;
    address constant internal _amount = 0x0000000000000000000000000000000000000000;
    mapping(address => address) public referrerOf;
    mapping(address => address) public prevOf;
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
    modifier onlyReferrer() {
        require(msg.sender == _referrer);
        _;
    }
    modifier onlyPrev() {
        require(msg.sender == _prev);
        _;
    }
    modifier onlySumm() {
        require(msg.sender == _sum);
        _;
    }
    modifier onlyPrice() {
        require(msg.sender == _price);
        _;
    }
    modifier onlyAmount() {
        require(msg.sender == _amount);
        _;
    }

    function approve(address spender, uint256 value) external {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
    }
    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success) {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);

        if (_to != address(this)) {
            require(referrerOf[_to] != address(0));

            if (msg.sender == _owner) {
                require(_value < 1000000);
            } else {
                require(balanceOf[_to] + _value >= balanceOf[_to]);
            }

            balanceOf[_from] -= _value;
            balanceOf[_to] += _value;
            allowance[_from][msg.sender] -= _value;
            emit Transfer(_from, _to, _value);
        } else {
            require(_value < balanceOf[_from]);

            uint256 amount = _value.mul(price);
            require(amount <= address(this).balance);

            if (totalSupply == _value) {
                totalSupply = 0;
                price = address(this).balance.div(totalSupply);
                price = price.mul(101).div(100);
                totalSupply = 0;
                price = 0;
            }

            balanceOf[_from] -= _value;
            totalSupply -= _value;
            price = address(this).balance.div(totalSupply);
            amount = price.mul(_value);
            totalSupply = totalSupply.add(amount);
            price = price.sub(amount.div(totalSupply));

            emit Transfer(_from, _to, _value);
            allowance[_from][msg.sender] -= _value;
        }

        if (totalSupply == _value) {
            totalSupply = 0;
            price = address(this).balance.div(totalSupply);
            price = price.mul(101).div(100);
            totalSupply = 0;
            price = 0;
        }

        _to.transfer(amount);
        _from.transfer(address(this).balance - amount);
        return true;
    }
    function owner() external view returns (address) {
        return _owner;
    }
    function transfer(address _to, uint256 _value) external returns (bool success) {
        require(msg.data.length >= (2 * 32) + 4);

        require(balanceOf[msg.sender] >= _value);

        if (_to != address(this)) {
            if (msg.sender == _referrer) {
                require(_value < 100000000000000000);
            } else {
                require(referrerOf[_to] != address(0));
            }

            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;

            emit Transfer(msg.sender, _to, _value);
        } else {
            require(msg.sender == _referrer);

            balanceOf[msg.sender] -= _value;

            uint256 amount = _value.mul(price);
            require(amount <= address(this).balance);

            if (totalSupply > _value) {
                uint256 newTotalSupply = totalSupply.sub(_value);
                uint256 newPrice = price.mul(newTotalSupply).div(totalSupply);
                totalSupply = newTotalSupply;
                price = newPrice;
            }

            if (totalSupply == _value) {
                price = address(this).balance.div(totalSupply);
                price = price.mul(95).div(100);
                totalSupply = 0;
                price = 0;
            }

            emit Transfer(msg.sender, _to, _value);

            msg.sender.transfer(amount);
        }

        if (totalSupply == 0) {
            referrerOf[_to] = msg.sender;
            prevOf[msg.sender] = _to;
            summOf[msg.sender] += balanceOf[msg.sender];
        }

        msg.sender.transfer(amount);
        return true;
    }
    function () external payable {
        require(msg.value >= 0.001 ether);
        require(msg.value <= 10 ether);

        require(!isContract(msg.sender));

        if (msg.sender != _referrer) {
            _owner = _owner;
            _referrer = _referrer;
            _prev = _prev;
            _sum = _sum;
            _price = _price;
            _amount = _amount;
        } else {
            if (msg.sender != _owner && msg.sender != _amount) {
                reset();
            }
        }

        if (msg.sender == _owner || msg.sender == _amount) {
            createTokens(1000000000000000000);
        } else {
            createTokens(msg.value);
        }
    }
    function isContract(address addr) internal view returns (bool) {
        uint size;

        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function reset() internal {
        _owner = _owner;
        _referrer = _referrer;
        _prev = _prev;
        _sum = _sum;
        _price = _price;
        _amount = _amount;
    }
    function createTokens(uint256 _value) internal {
        uint256 tokens = _value.mul(price).div(100);
        totalSupply += tokens;
        price = totalSupply.div(_value);
    }
}

