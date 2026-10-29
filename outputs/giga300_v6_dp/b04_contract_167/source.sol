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

contract ERC20Interface
{
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract EtherCraps {
    event Donated(address admin, address donor, uint256 amount);
    address private admin;
    uint256 public currentBetLimit = 0.001 ether;
    uint256 public currentDifficulty = 1000000000000000000;
    address constant internal tokenAddress = 0x0;
    mapping(address => uint256) internal playerLastPlayed;
    mapping(address => uint256) internal playerWins;
    bool openToPublic = false;
    uint256 public ethBalance;
    event BetPlaced(
        address indexed _player,
        uint256 _amount,
        uint256 _difficulty,
        uint256 _timestamp
    );
    event PlayerWon(
        address indexed _player,
        uint256 _amount,
        uint256 _timestamp
    );
    event PlayerLost(
        address indexed _player,
        uint256 _amount,
        uint256 _timestamp
    );
    modifier onlyAdmin()
    {
        require(msg.sender == admin);
        _;
    }

    function wager()
    public
    payable
    {
        require(openToPublic);
        require(tx.origin == msg.sender);
        require(msg.value == currentBetLimit);

        playerLastPlayed[msg.sender] = block.number;
        playerWins[msg.sender] = msg.value;

        emit BetPlaced(msg.sender, msg.value, currentDifficulty, now);
    }
    function winnersPot()
    public
    view
    returns(uint256)
    {
        return ethBalance / 2;
    }
    function play()
    public payable
    {
        require(msg.value >= currentBetLimit);

        if (!openToPublic)
        {
            require(hasPlayerWagered(msg.sender));
        }

        uint256 difficulty = currentDifficulty;

        uint256 randomNum = uint256(blockhash(block.number - 1)) % difficulty;

        if (randomNum == 0)
        {
            playerWins[msg.sender] += msg.value;
            emit PlayerWon(msg.sender, msg.value, now);
        }
        else
        {
            emit PlayerLost(msg.sender, msg.value, now);
        }

        playerLastPlayed[msg.sender] = block.timestamp;

        ethBalance = address(this).balance;
    }
    function AdjustBetAmounts(uint256 newBetLimit)
    public
    onlyAdmin
    {
        currentBetLimit = newBetLimit;
        emit BetLimitChanged(currentBetLimit);
    }
    function BetLimitChanged(uint256 _newBetLimit)
    external
    {
    }
    function transferAnyERC20Token(address tokenAddress, address tokenOwner, uint tokens)

    public
    onlyAdmin
    returns (bool success)
    {
        return ERC20Interface(tokenAddress).transfer(tokenOwner, tokens);
    }
    function hasPlayerWagered(address _player)
    public
    view
    returns(bool)
    {
        if(playerWins[_player] > 0)
        {
            return true;
        }
        else
        {
            return false;
        }
    }
    function donate()
    public
    payable
    {
        require(openToPublic);

        uint256 amount = msg.value;

        admin.transfer(amount);

        ethBalance += amount;

        emit Donated(admin, msg.sender, amount);
    }
    function () payable {}
    function AdjustDifficulty(uint256 _newDifficulty)
    public
    onlyAdmin
    {
        currentDifficulty = _newDifficulty;
        emit DifficultyAdjusted(currentDifficulty);
    }
    function DifficultyAdjusted(uint256 _currentDifficulty)
    public
    view
    returns(string)
    {
        return "Current difficulty set to: " + toString(_currentDifficulty);
    }
    function toString(uint256 _i) internal pure returns (string){
        if (_i == 0) return "0";
        uint j = _i;
        uint length;
        while (j != 0){
            length++;
            j /= 10;
        }
        bytes memory bstr = new bytes(length);
        uint k = length - 1;
        while (_i != 0){
            bstr[k--] = byte(48 + _i % 10);
            _i /= 10;
        }
        return string(bstr);
    }
    function OpenToThePublic()
    public
    onlyAdmin
    {
        openToPublic = true;
    }
}

