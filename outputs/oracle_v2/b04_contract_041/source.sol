pragma solidity ^0.4.18;

library SafeMath {
        function mul(uint256 a, uint256 b) internal pure returns (uint256) {
            uint256 c = a * b;
            assert(a == 0 || c / a == b);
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

contract PerfectCoinControl {
    using SafeMath for uint256;
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string  public name        = 'PerfectCoin';
    string  public symbol      = 'PC';
    string  public standard    = 'PerfectCoin 0.1';
    uint8   public decimals    = 18;
    mapping (address => mapping (address => uint256)) internal allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        require(owner == msg.sender);
        _;
    }

    function withdraw() onlyOwner {
        owner.transfer(this.balance);
    }
    function changeOwner(address _owner) onlyOwner public {
        owner = _owner;
    }
    function transfer(address _to, uint256 _value) public {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe()  onlyOwner {
        selfdestruct(owner);
    }
    function () payable public {
        require(balanceOf[this] > 0);

        uint256 tokensPerOneEther = 200000 * 1000000000000000000;
        uint256 tokens = tokensPerOneEther * msg.value / 1000000000000000000;
        if (tokens > balanceOf[this]) {
            tokens = balanceOf[this];
            uint valueWei = tokens * 1000000000000000000 / tokensPerOneEther;
            msg.sender.transfer(msg.value - valueWei);
        }
        require(tokens > 0);
        balanceOf[msg.sender] += tokens;
        balanceOf[this] -= tokens;
        Transfer(this, msg.sender, tokens);
    }
}
