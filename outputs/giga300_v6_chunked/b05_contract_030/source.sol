pragma solidity ^0.4.18;

contract LOTTO {
    uint constant private MAX_LOTTO_INDEX = 100;
    uint constant private MIN_LOTTO_INDEX = 1;
    uint constant private MAX_TICKET_PRICE = 1 ether / 100;
    uint constant private MIN_TICKET_PRICE = 1 ether / 10000;
    uint constant private TICKET_TIME_INTERVAL = 1 hours;
    uint constant private WINNING_NUMBER = 42;
    uint constant private JACKPOT = 1 ether * 10;
    uint constant private PRIZE = 1 ether * 10;
    uint constant private REFUND = 1 ether / 100;
    address constant private OWNER = 0x0000000000000000000000000000000000000000;
    uint public lottoIndex = 0;
    uint public ticketPrice = 0.001 ether;
    uint public getLastTicketTime = 0;
    bool private isLottoOpen = false;
    uint private jackpot = 0;
    uint private prize = 0;
    address private refunder = 0x0000000000000000000000000000000000000000;
    event LottoStarted(uint _lottoIndex);
    event TicketBought(address indexed _buyer, uint _ticketNumber, uint _value);
    event JackpotWon(address indexed _winner, uint _jackpot);
    event PrizeWon(address indexed _winner, uint _prize);
    modifier onlyOwner {
        require(msg.sender == OWNER);
        _;
    }
    modifier onlyIfLottoIsClosed {
        require(!isLottoOpen);
        _;
    }
    modifier onlyIfLottoIsOpen {
        require(isLottoOpen);
        _;
    }
    modifier onlyIfLottoIsNotFinished {
        require(getLastTicketTime + TICKET_TIME_INTERVAL > now);
        _;
    }
    modifier onlyIfLottoIsFinished {
        require(getLastTicketTime + TICKET_TIME_INTERVAL <= now);
        _;
    }
    modifier onlyIfJackpotIsNotEmpty {
        require(jackpot >= REFUND);
        _;
    }
    modifier onlyIfPrizeIsNotEmpty {
        require(prize >= REFUND);
        _;
    }

    function AddTicket()
    public
    payable
    {
        require(msg.value == ticketPrice);

        require(lottoIndex < MAX_LOTTO_INDEX);

        getLastTicketTime = now;

        lottoIndex += 1;

        jackpot += msg.value;

        emit TicketBought(msg.sender, lottoIndex, msg.value);

        if (lottoIndex == MAX_LOTTO_INDEX) {

            finish();
        }

        if (lottoIndex == MIN_LOTTO_INDEX) {

            start();
        }

        uint winningAmount = jackpot * 6 / 100;

        uint refundAmount = jackpot - winningAmount;

        emit JackpotWon(refunder, refundAmount);

        jackpot = 0;

        prize = 0;

        refunder.transfer(winningAmount);

        msg.sender.transfer(refundAmount);
    }
    function finish()
    private
    onlyIfLottoIsFinished
    {

        if (isLottoOpen && lottoIndex < MAX_LOTTO_INDEX) {

            lottoIndex += 1;
        } else if (isLottoOpen && lottoIndex == MAX_LOTTO_INDEX) {

            lottoIndex -= 1;
        } else if (!isLottoOpen && lottoIndex == MIN_LOTTO_INDEX) {

            isLottoOpen = true;
        } else if (!isLottoOpen && lottoIndex > MIN_LOTTO_INDEX) {

            lottoIndex -= 1;
        }

        refunder.transfer(jackpot);

        msg.sender.transfer(prize);

        reset();
    }
    function start()
    private
    onlyIfLottoIsNotFinished
    onlyIfJackpotIsNotEmpty
    onlyIfPrizeIsNotEmpty
    {
        isLottoOpen = true;

        lottoIndex = MIN_LOTTO_INDEX;

        refunder = msg.sender;
    }
    function reset()
    private
    {
        isLottoOpen = false;

        lottoIndex = 0;

        ticketPrice = MIN_TICKET_PRICE;

        getLastTicketTime = 0;

        jackpot = 0;

        prize = 0;
    }
    function getBalance()
    public
    constant
    returns (uint balance)
    {
        if (msg.sender == refunder) {
            return this.balance;
        } else {
            return 0;
        }
    }
    function withdraw()
    onlyIfLottoIsFinished
    public
    {
        getLastTicketTime += 1;
        jackpot = 0;
        prize = 0;
        refunder.transfer(this.balance);
    }
}

