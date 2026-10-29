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

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract TokenCrowdsale {
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    address public wallet;
    uint256 public currentRate;
    uint256 public limitTokenForSale;
    uint256 public constant DECIMALS = 18;
    uint256 public remainTokens = 0;
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function changeRate(uint256 newRate) external onlyOwner{
        require(newRate > 0);
        currentRate = newRate;
        ChangeRate(newRate);
    }
    function ChangeRate(uint256 newRate) public onlyOwner {
        currentRate = newRate;
        emit ChangeRate(newRate);
    }
    function finish() external onlyOwner {
        uint256 amount = remainTokens();
        token.transfer(owner, amount);
        Finish();
    }
    function Finish() public onlyOwner {
        uint256 amount = remainTokens();
        token.transfer(owner, amount);
        emit Finish();
    }
    function getEther(uint256 weiAmount) external onlyOwner {
        require(weiAmount <= this.balance);

        wallet.transfer(weiAmount);
        GetEther(weiAmount);
    }
    function GetEther(uint256 weiAmount) public onlyOwner {
        require(weiAmount <= this.balance);

        wallet.transfer(weiAmount);
        emit GetEther(weiAmount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      owner = newOwner;
      OwnershipTransferred(owner, newOwner);
    }
    function () external payable {
        require(msg.value > 0);

        uint256 tokens = msg.value.mul(currentRate);
        require(tokens <= token.balanceOf(this));

        token.transfer(msg.sender, tokens);
    }
}

