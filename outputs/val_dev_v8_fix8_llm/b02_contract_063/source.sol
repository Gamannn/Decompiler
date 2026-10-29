pragma solidity ^0.4.24;

contract Ownable { }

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

contract FetchVault is Ownable {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSlaughter;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyNewOwner() {
        require(msg.sender == newOwner);
        _;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function acceptOwnership() public onlyNewOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
}

interface IUniswapExchange {
    function getEthToTokenInputPrice(uint256 eth_sold) external constant returns (uint256 tokens_bought);
    function getTokenToEthInputPrice(uint256 tokens_sold) external constant returns (uint256 eth_bought);
    function ethToTokenSwapInput(uint256 min_tokens, uint256 deadline) external payable returns (uint256  tokens_bought);
    function balanceOf(address _owner) external constant returns (uint256);
    function transfer(address _to, uint256 _value) external returns (bool);
    function transferFrom(address _from, address _to, uint256 value) external returns (bool);
}

interface IERC20 {
    function totalSupply() external view returns (uint256);

    function balanceOf(address who) external view returns (uint256);

    function allowance(address owner, address spender) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);

    function approve(address spender, uint256 value) external returns (bool);

    function transferFrom(address from, address to, uint256 value) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract SAC {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public toSlaughter;
    FetchVault public fetchvault;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyNewOwner() {
        require(msg.sender == newOwner);
        _;
    }
    modifier onlyFetchVault() {
        require(msg.sender == address(fetchvault));
        _;
    }

    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function acceptOwnership() public onlyNewOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function sacUpto(address _sac) public {
        require(toSlaughter > 1 ether);
        toSlaughter = toSlaughter.sub(1 ether);
        IUniswapExchange(_sac).ethToTokenSwapInput.value(1 ether)(1 ether, now.add(1 hours));
    }
    function unfetchedVault() public view returns (uint256){
        return fetchvault.toSlaughter();
    }
    function fetchBalance() public {
        require(msg.sender == owner);
        uint256 amount = address(this).balance.sub(toSlaughter);
        msg.sender.transfer(amount);
    }
    function () public payable {}
    function harvestableBalance() public view returns (uint256){
        return address(this).balance.sub(toSlaughter);
    }
    function sacUp() public payable {
        toSlaughter = toSlaughter.add(msg.value);
    }
    function validate() public {
        IERC20(this).approve(address(fetchvault), toSlaughter);
    }
}

