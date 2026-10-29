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
    function bet() payable public {
        require(gameState == GameState.Running);
        require(msg.value >= minEth && msg.value <= maxEth);
        require(opponent != address(0));
        require(tokenContract.transferFrom(msg.sender, this, msg.value));

        ethQuantity = ethQuantity.add(msg.value);
        opponentAmount = opponentAmount.add(msg.value.mul(99).div(100));

        if (ethQuantity >= maxEth) {
            gameState = GameState.Finished;
        }
    }
    function random(uint64 seed) view public returns (uint64) {
        return uint64(uint(blockhash(block.number - 1)) ^ uint(seed) ^ now);
    }
    function withdraw(uint amount) external onlyOwner {
        require(amount < this.balance.sub(opponentAmount));
        msg.sender.transfer(amount);
    }
    function acceptOwnership() public {
        require(msg.sender == owner);
        owner = msg.sender;
    }
}

