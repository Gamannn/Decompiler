pragma solidity ^0.4.20;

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

contract EtherHellFaucetGame {
    address private admin;
    uint public currentBetLimit = 0.001 ether;
    uint public currentDifficulty = 10**18;
    address constant private _winningNumberHash =
    0x0000000000000000000000000000000000000000000000000000000000000001;
    address public winnersPot;
    mapping (address => uint) pendingWithdrawals;
    mapping (address => bool) public hasPlayerWagered;
    bool openToPublic;
    uint lastPlayedBlock;
    event BetPlaced(
        address indexed player,
        uint difficulty,
        uint betSize
    );
    event PlayerWon(
        address indexed player,
        uint winnings
    );
    modifier onlyAdmin()
    {
        require(msg.sender == admin);
        _;
    }
    modifier isOpenToPublic()
    {
        require(openToPublic);
        _;
    }
    modifier isUnderEthBalanceLimit()
    {
        require(msg.value >= currentBetLimit);
        _;
    }
    modifier isUnderDifficultyLimit()
    {
        require(currentDifficulty > msg.data.length);
        _;
    }
    modifier isNotAContract()
    {
        require(tx.origin == msg.sender);
        _;
    }

    function ethBalance()
    public
    view
    returns (uint)
    {
        return this.balance;
    }
    function wager()
    isOpenToPublic
    isNotAContract
    isUnderEthBalanceLimit
    payable
    public
    {

        hasPlayerWagered[msg.sender] = block.number;
        pendingWithdrawals[msg.sender] = msg.value;
        BetPlaced(msg.sender, currentDifficulty, msg.value);
    }
    function play()
    isOpenToPublic
    isNotAContract
    payable
    public
    {

        require(hasPlayerWagered[msg.sender] != 0);

        require(pendingWithdrawals[msg.sender] != 0);

        require(block.number >= hasPlayerWagered[msg.sender]);

        uint winningNumber = uint(keccak256(_winningNumberHash, block.blockhash(lastPlayedBlock)));

        if(winningNumber % 2 == 0)
        {
            pendingWithdrawals[winnersPot] += pendingWithdrawals[msg.sender];
            delete pendingWithdrawals[msg.sender];

            PlayerWon(winnersPot, pendingWithdrawals[winnersPot]);
        }
        else
        {
            pendingWithdrawals[msg.sender] *= 2;
            PlayerWon(msg.sender, pendingWithdrawals[msg.sender]);
        }

        delete hasPlayerWagered[msg.sender];
        lastPlayedBlock = block.number;
    }
    function AdjustBetAmounts(uint newEtherAmount)
    onlyAdmin
    public
    {
        currentBetLimit = newEtherAmount;
        emit BetAmountAdjusted(currentBetLimit);
    }
    function emit BetAmountAdjusted(uint newEtherAmount);
    function donate()
    isOpenToPublic()
    payable
    public
    {
        deposit();
    }
    function deposit()
    private
    isNotAContract()
    payable
    {
        admin.call.value(msg.value)();
        pendingWithdrawals[admin] += msg.value;

        emit Donated(msg.value, admin);
    }
    function () payable
    external
    {

    }
    function AdjustDifficulty(uint _newDifficulty)
    onlyAdmin()
    public
    {
        currentDifficulty = _newDifficulty;

        emit DifficultyAdjusted(currentDifficulty);
    }
    function OpenToThePublic()
    onlyAdmin()
    public
    {
        openToPublic = true;
    }
}

