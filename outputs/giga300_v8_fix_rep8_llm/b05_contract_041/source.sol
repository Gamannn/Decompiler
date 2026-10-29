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

contract EtherBet {
    using SafeMath for uint256;
    address public owner;
    GameState public gameState;
    uint256 public createTime;
    uint256 public gameCount;
    uint256 public minEth;
    uint256 public maxEth;
    uint256 public cut;
    uint256 public ethQuantity;
    uint256 public opponentAmount;
    address public opponent;
    uint256 private seed;
    ERC20 public tokenContract;
    enum GameState { Running, Finished }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        bet();
    }
    function bet() public payable {
        require(gameState == GameState.Running);
        require(msg.value >= minEth && msg.value <= maxEth);
        require(opponent != address(0));
        require(tokenContract.balanceOf(msg.sender) > 0);

        if (ethQuantity == 0) {
            ethQuantity = msg.value.mul(9).div(10);
        } else {
            ethQuantity = ethQuantity.add(msg.value.mul(9).div(10));
        }

        opponentAmount = opponentAmount.add(msg.value);

        if (opponentAmount >= ethQuantity.mul(2)) {
            uint256 winAmount = ethQuantity.mul(2).sub(opponentAmount);
            opponent.send(winAmount);
            opponentAmount = 0;
            ethQuantity = 0;
            gameCount++;
            if (gameCount % 10 == 0) {
                ethQuantity = ethQuantity.mul(2);
            }
        }
    }
    function random(uint64 nonce) public view returns (uint64 randomNumber) {
        bytes32 hash = keccak256(block.blockhash(block.number), owner);
        seed = uint256(hash);
        return uint64(seed % nonce);
    }
    function setTokenAddress(address _tokenAddress) public onlyOwner {
        tokenContract = ERC20(_tokenAddress);
    }
    function withdraw(uint amount) public onlyOwner {
        require(opponent != address(0));

        uint balance = address(this).balance.sub(opponentAmount);
        require(balance >= amount);

        msg.sender.transfer(amount);
    }
    function setMaxEth(uint256 _maxEth) public onlyOwner {
        require(_maxEth >= 1 finney);
        maxEth = _maxEth;
    }
    function setFinished() external onlyOwner {
        gameState = GameState.Finished;
    }
    function setCut(uint256 _cut) external onlyOwner {
        require(_cut > 0 && _cut < 20);
        cut = _cut;
    }
    function acceptOwnership(address newOwner) public {
        require(msg.sender == owner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setMinEth(uint256 _minEth) external onlyOwner {
        require(_minEth >= 1 finney);
        minEth = _minEth;
    }
    function setRunning() external onlyOwner {
        gameState = GameState.Running;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

