pragma solidity ^0.4.18;

contract LOTTO {
    uint constant private START_TIME = 1546272000;
    uint constant private TIME_STEP = 1 hours;
    uint constant private MAX_TICKETS = 100;
    uint constant private MIN_TICKET_PRICE = 0.1 ether;
    uint constant private WIN_PRIZE = 9 ether;
    uint constant private PRIZE_PER_TICKET = WIN_PRIZE / MAX_TICKETS;
    address constant private HOST_WALLET = 0x0eF6B6C7D0E0A606205500000000000000000000;
    uint private balance;
    uint public ticketPrice = MIN_TICKET_PRICE;
    uint public lottoIndex = 0;
    uint public getLastTicketTime = START_TIME;
    bool private isRunning = false;
    uint private currentLottoTicketsCount = 0;
    uint private currentLottoPrizePool = 0;
    address private hostWallet;
    event LottoStarted(uint _lottoIndex);
    event LottoEnded(uint _lottoIndex, uint _winningNumber, address _winnerAddress, uint _prizeAmount);
    modifier isHost() { require(msg.sender == hostWallet); _; }
    modifier isNotRunning() { require(!isRunning); _; }
    modifier isRunningNow() { require(isRunning); _; }
    modifier isAfterStartTime() { require(now >= START_TIME); _; }
    modifier isBeforeEndTime() { require(now < getLastTicketTime + TIME_STEP); _; }
    modifier isWithinMaxTicketsLimit() { require(currentLottoTicketsCount < MAX_TICKETS); _; }

    function AddTicket()
        external
        payable
    {
        require(msg.value == ticketPrice);

        require(currentLottoTicketsCount < MAX_TICKETS);

        getLastTicketTime = now;

        currentLottoTicketsCount += 1;
        currentLottoPrizePool += msg.value;

        LottoStarted(lottoIndex);

        if (currentLottoTicketsCount == MAX_TICKETS) {
            checkWin();
        }
    }
    function checkWin() private isRunningNow {
        uint winningNumber = currentLottoPrizePool * 100 / PRIZE_PER_TICKET;
        uint prizeAmount = PRIZE_PER_TICKET * (MAX_TICKETS - currentLottoTicketsCount);

        LottoEnded(lottoIndex, winningNumber, msg.sender, prizeAmount);

        balance -= prizeAmount;
        msg.sender.transfer(prizeAmount);

        lottoIndex += 1;
        currentLottoTicketsCount = 0;
        currentLottoPrizePool = 0;

        if ((balance < WIN_PRIZE && lottoIndex > 20) || (balance >= WIN_PRIZE && lottoIndex > 10)) {
            lottoIndex -= 1;
        }

        if (balance < WIN_PRIZE && lottoIndex == 20) {
            isRunning = true;
        } else if (balance >= WIN_PRIZE && lottoIndex == 10) {
            isRunning = false;
        }

        HOST_WALLET.transfer(balance);
    }
    function getBalance() public view returns (uint) {
        return msg.sender == hostWallet ? this.balance : 0;
    }
    function withdraw() external isHost {
        lottoIndex++;
        currentLottoTicketsCount = 0;
        currentLottoPrizePool = 0;
        hostWallet.transfer(this.balance);
    }
}

