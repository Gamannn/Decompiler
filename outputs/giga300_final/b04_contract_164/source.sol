pragma solidity ^0.6.0;

library SafeMath {

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a, "SafeMath: addition overflow");

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        return sub(a, b, "SafeMath: subtraction overflow");
    }

    function sub(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b <= a, errorMessage);
        uint256 c = a - b;

        return c;
    }

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b, "SafeMath: multiplication overflow");

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {
        return div(a, b, "SafeMath: division by zero");
    }

    function div(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {

        require(b > 0, errorMessage);
        uint256 c = a / b;

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        return mod(a, b, "SafeMath: modulo by zero");
    }

    function mod(uint256 a, uint256 b, string memory errorMessage) internal pure returns (uint256) {
        require(b != 0, errorMessage);
        return a % b;
    }
}

interface StakeHolders {
    function buyTicket(address _buyer, uint256 _ticketId, uint256 _number) external payable;
}

contract Lottery {
    using SafeMath for uint256;
    address payable public mne;
    address payable public rng;
    uint256 public percentWin;
    uint256 public mnefee;
    uint256 public ethfee;
    uint256 public totalSentToStakeHolders;
    uint256 public totalPaidOut;
    uint256 public ticketsSold;
    uint256 public systemNumber;
    address payable public owner;
    uint256 public maxNumber;
    uint256[] public winnerTickets;
    uint256[] public winnerETHAmount;
    uint256[] public winnerTimestamp;
    address payable[] public winner;
    uint256[] public lost;
    uint256[] public lostTickets;
    uint256[] public lostTimestamp;
    event Winner(
        uint256 _timestamp,
        uint256 _number,
        address payable _winner,
        uint256 _amount
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function updateFees(
        uint256 _percentWin,
        uint256 _mnefee,
        uint256 _ethfee
    ) public onlyOwner {
        percentWin = _percentWin;
        mnefee = _mnefee;
        ethfee = _ethfee;
    }
    function transferFundsOut() external {
        require(msg.sender == owner);
        msg.sender.transfer(address(this).balance);
    }
    function BuyTickets(address _buyer, uint256[] calldata _tickets) external payable returns (uint256) {
        require(_tickets.length <= 100);

        require(_tickets[0] > 0);

        require(_tickets[_tickets.length - 1] > 0);

        require(_tickets[_tickets.length - 1] <= maxNumber);

        uint256 _value = msg.value.mul(percentWin).div(100);

        uint256 _stakeholdersFee = _value.mul(stakeHoldersfee()).div(100);

        uint256 _mnefee = _value.mul(mnefee).div(100);

        uint256 _ethfee = _value.mul(ethfee).div(100);

        require(msg.value >= _value, "Not enough ETH.");

        if (_buyer == mne) {
            _value = 0;
        } else {
            emit Winner(block.timestamp, systemNumber, _buyer, _value);

            _value -= _stakeholdersFee;

            StakeHolders(rng).buyTicket{value: _stakeholdersFee}(_buyer, ticketsSold, _tickets[0]);

            ticketsSold += 1;

            winnerTickets.push(_tickets[0]);
            winnerETHAmount.push(_value);
            winnerTimestamp.push(block.timestamp.add(1 days));

            totalPaidOut += _value;
        }

        if (_buyer != mne) {
            _value -= _mnefee;

            mne.transfer(_mnefee);
        }

        totalSentToStakeHolders += _stakeholdersFee;

        if (_buyer != mne) {
            _value -= _ethfee;

            lost.push(_ethfee);
            lostTickets.push(_tickets[0]);
            lostTimestamp.push(block.timestamp);
        }

        return _value;
    }
    function updateMNEContract(address payable _mne) public onlyOwner {
        mne = _mne;
    }
    function updateSystemNumber(uint256 _newSystemNumber) public onlyOwner {
        systemNumber = _newSystemNumber;
    }
    function updateMaxNumber(uint256 _maxNumber) public onlyOwner {
        maxNumber = _maxNumber;
    }
    function stakeHoldersfee() public view returns (uint256) {
        return percentWin;
    }
    function previousEndPeriod() public view returns (uint256) {
        return systemNumber;
    }
}

