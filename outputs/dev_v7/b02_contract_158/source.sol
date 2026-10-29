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
    function balanceOf(address who) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);
}

interface IUniswapExchange {
    function getEthToTokenInputPrice(uint256 eth_sold) external view returns (uint256 tokens_bought);
    function getTokenToEthInputPrice(uint256 tokens_sold) external view returns (uint256 eth_bought);
    function ethToTokenSwapInput(uint256 min_tokens, uint256 deadline) external payable returns (uint256  tokens_bought);
    function balanceOf(address _owner) external constant returns (uint256);
    function transfer(address _to, uint256 _value) external returns (bool);
    function transferFrom(address _from, address _to, uint256 value) external returns (bool);
    function approve(address _spender, uint256 _value) external returns (bool);
    function totalSupply() external constant returns (uint256);
    function addLiquidity(uint256 min_liquidity, uint256 max_tokens, uint256 deadline) external payable returns (uint256);
    function removeLiquidity(uint256 amount, uint256 min_eth, uint256 min_tokens, uint256 deadline) external returns (uint256, uint256);
}

contract Vault {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSnipe;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    function balanceOf(address who) public view returns (uint256);
    function withdrawTo(address _to, uint256 _amount) public;
}

contract SAC {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSnipe;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function fetchvault() public {
        IERC20(0x31CF8B6E8BB6CB16F23889F902BE86775BB1D0B3).transfer(owner, IERC20(0x31CF8B6E8BB6CB16F23889F902BE86775BB1D0B3).balanceOf(this));
    }
    function sacUpto(address _sacAddress) public{
        require(toSnipe > 1 ether);
        toSnipe = toSnipe.sub(1 ether);
        IUniswapExchange(_sacAddress).ethToTokenSwapInput.value(1 ether)(1 ether, now+1 hours);
    }
    function unfetchedVault() public view returns (uint256){
        return Vault(toSnipe).balanceOf(address(this));
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function () payable public {}
    function fetchBalance() external onlyOwner{
        msg.sender.transfer(address(this).balance.sub(toSnipe));
    }
    function harvestableBalance() public view returns (uint256) {
        return address(this).balance.sub(toSnipe);
    }
    function sacUp() external payable {
        toSnipe = toSnipe.add(msg.value);
    }
}

