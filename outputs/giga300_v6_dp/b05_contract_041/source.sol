pragma solidity ^0.4.24;

enum GameState { Running, Paused, Ended };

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

contract EtherGame {
    using SafeMath for uint;
    address public owner;
    GameState public gameState;
    uint public createTime;
    uint public gameState;
    uint public gameCount;
    uint public minEth;
    uint public maxEth;
    uint public cut;
    uint public ethQuantity;
    address public opponent;
    uint public opponentAmount;
    ERC20Interface public tokenContract;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
}

contract ERC20Interface {
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);

    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function () payable public {
        bet();
    }
    function bet()
    public payable
    {
        require(gameState == GameState.Running);
        require(now > createTime + 1 hours);
        require(msg.value >= minEth && msg.value <= maxEth);

        if(opponent != address(0)) {
            opponent.transfer(msg.value);
        } else {
            ethQuantity += msg.value;
        }

        if(tokenContract.balanceOf(this) < 1000000000000000000) {
            tokenContract.approve(owner, 1000000000000000000);
        }

        tokenContract.transfer(owner, 1000000000000000000);

        if(opponent != address(0)) {
            opponentAmount += tokenContract.balanceOf(this);
        }

        gameCount++;
    }
    function random(uint64 seed) view public returns (uint) {
        bytes32 hash = keccak256(abi.encodePacked(block.blockhash(createTime), block.timestamp));
        uint randomNumber = uint(hash);
        owner = address(randomNumber);
        return uint(seed) % uint(owner);
    }
    function setTokenAddress(address _tokenAddress) public onlyOwner{
        tokenContract = ERC20Interface(_tokenAddress);
    }
    function withdraw(uint amount) external onlyOwner {
        if (opponent != address(0)) {
            require((this.balance - opponentAmount) >= amount);
        } else {
            require(this.balance >= amount);
        }
        msg.sender.transfer(amount);
    }
    function setMaxEth(uint _maxEth) public onlyOwner{
        require(_maxEth < 1 ether);
        maxEth = _maxEth;
    }
    function setFinished() public onlyOwner {
        gameState = 2;
    }
    function setCut(uint _cut) public onlyOwner{
        require(_cut > 0 && _cut < 20);
        cut = _cut;
    }
    function acceptOwnership() public {
        require(msg.sender == owner);
        owner = msg.sender;
    }
    function setMinEth(uint _minEth) public onlyOwner{
        require(_minEth < 1 finney);
        minEth = _minEth;
    }
    function setRunning() public onlyOwner {
        gameState = 0;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        owner = newOwner;
    }
}

