pragma solidity ^0.4.18;

contract EtherBet {
    address public owner;
    address newOwner;
    uint public createTime;
    string public gameState;
    uint public gameCount;
    uint public minEth;
    uint public maxEth;
    uint public cut;
    uint public ethQuantity;
    address public opponent;
    uint public opponentAmount;
    ERC20 tokenContract;
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {

        if (msg.value > 0 && msg.value >= minEth && msg.value <= maxEth) {
            bet();
        } else if (msg.value == 0) {
            checkGame();
        }

    }
    function bet() payable external {

        if (gameState == "running") {
            require(msg.value >= minEth && msg.value <= maxEth);

            if (msg.value > ethQuantity) {
                msg.sender.transfer(ethQuantity);
                ethQuantity = msg.value;
            } else {
                ethQuantity += msg.value;
            }

            if (opponent != address(0)) {
                opponent.send(opponentAmount);
                opponentAmount = 0;
            }

            if (ethQuantity >= maxEth) {
                finishGame();
            }
        } else if (gameState == "finished") {
            require(msg.value >= minEth && msg.value <= maxEth);

            if (msg.value > ethQuantity) {
                msg.sender.transfer(ethQuantity);
                ethQuantity = msg.value;
            } else {
                ethQuantity += msg.value;
            }

            if (opponent != address(0)) {
                opponent.send(opponentAmount);
                opponentAmount = 0;
            }

            if (ethQuantity >= maxEth) {
                finishGame();
            }
        } else if (gameState == "waiting") {
            require(msg.value >= minEth && msg.value <= maxEth);

            if (msg.value > ethQuantity) {
                msg.sender.transfer(ethQuantity);
                ethQuantity = msg.value;
            } else {
                ethQuantity += msg.value;
            }

            if (opponent != address(0)) {
                opponent.send(opponentAmount);
                opponentAmount = 0;
            }

            if (ethQuantity >= maxEth) {
                finishGame();
            }
        }
    }
    function random(uint64 seed) view public returns (uint) {
        return uint(keccak256(blockhash(block.number - 1), seed, now)) % seed;
    }
    function setTokenAddress(address _tokenAddress) external onlyOwner {
        tokenContract = ERC20(_tokenAddress);
    }
    function withdraw(uint amount) external onlyOwner {
        if(opponent != address(0)) {
            require((this.balance - opponentAmount) >= amount);
        } else {
            require(this.balance >= amount);
        }

        msg.sender.transfer(amount);
    }
    function setMaxEth(uint _maxEth) public onlyOwner{
        require(_maxEth >= 1 finney);
        maxEth = _maxEth;
    }
    function tokenContract() external constant returns (ERC20) {
        return tokenContract;
    }
    function setFinished() external onlyOwner {
        gameState = "finished";
    }
    function setCut(uint _cut) public onlyOwner{
        require(_cut > 0 && _cut <= 20);
        cut = _cut;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setMinEth(uint _minEth) public onlyOwner{
        require(_minEth >= 1 finney);
        minEth = _minEth;
    }
    function setRunning() external onlyOwner {
        gameState = "running";
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

