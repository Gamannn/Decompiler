pragma solidity ^0.4.18;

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

contract ONUP_TOKEN {
    using SafeMath for uint256;
    string public constant name = "ONUP TOKEN";
    string public constant symbol = "ONUP";
    uint8 public constant decimals = 6;
    uint256 public totalSupply = 1000000000 * (10 ** uint256(decimals));
    uint256 public price = 1000000000000000000;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    address public owner;
    address constant private _dev1 = 0x9B6F6C7E6A666666666666666666666666666666;
    address constant private _dev2 = 0xB6F6C7E6A6666666666666666666666666666666;
    address constant private _dev3 = 0xC7E6A66666666666666666666666666666666666;
    address constant private _dev4 = 0xD666666666666666666666666666666666666666;
    address constant private _dev5 = 0xE666666666666666666666666666666666666666;
    address public referrerOf;
    mapping(address => address) public referrerOf;
    mapping(address => uint256) public prevOf;
    mapping(address => uint256) public summOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
    }
    function () external payable {
        require(msg.value >= 0.1 ether);
        require(msg.value <= 10 ether);

        require(referrerOf[msg.sender] != address(0));

        if (msg.sender != _dev1 && msg.sender != _dev2 && msg.sender != _dev3 && msg.sender != _dev4 && msg.sender != _dev5) {
            createTokens();
        } else {
            createTokensForDev();
        }
    }
    function createTokens() private {
        uint256 tokens = msg.value.mul(price).div(100);
        totalSupply = totalSupply.add(tokens);
        price = price.add(tokens.div(100));
    }
    function createTokensForDev() private {
        uint256 tokens = msg.value.mul(price).div(100);
        totalSupply = totalSupply.add(tokens);
        price = price.add(tokens.div(100));

        _dev1.transfer(msg.value.mul(10).div(100));
        _dev2.transfer(msg.value.mul(10).div(100));
        _dev3.transfer(msg.value.mul(10).div(100));
        _dev4.transfer(msg.value.mul(10).div(100));
        _dev5.transfer(msg.value.mul(10).div(100));
    }
}

// dropped 2 malformed fragment(s) from the model output
