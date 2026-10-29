pragma solidity ^0.4.24;

contract DepositContract {
    mapping (address => uint256) public showDeposit;
    mapping (address => uint256) public showLastChange;
    uint256 percent = 1;
    address ownerAddress = 0x0000000000000000000000000000000000000000;
    address developerAddress = 0x0000000000000000000000000000000000000000;
    address supportAddress = 0x0000000000000000000000000000000000000000;
    event DepositEvent(address indexed sender, uint256 value);
    event WithdrawalEvent(address indexed sender, uint256 value);
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function showUnpayedPercent(address _sender) public view returns(uint256){
        uint256 blocksCount = block.number - showLastChange[_sender];
        return ((showDeposit[_sender] * getPercent(_sender)) / 1 ether) * blocksCount / 1 weeks;
    }
    function getPercent(address _sender) internal view returns(uint256){
        if(showDeposit[_sender] >= 1 ether && showDeposit[_sender] <= 5 ether) {
            return 500;
        } else if(showDeposit[_sender] > 5 ether && showDeposit[_sender] <= 10 ether) {
            return 750;
        } else if(showDeposit[_sender] > 10 ether && showDeposit[_sender] <= 20 ether) {
            return 1000;
        } else if(showDeposit[_sender] > 20 ether && showDeposit[_sender] <= 50 ether) {
            return 1500;
        } else if(showDeposit[_sender] > 50 ether) {
            return 300;
        }
    }
    function () payable public {
        address _sender = msg.sender;
        uint256 _value = msg.value;

        require((_value >= percent && !_value.isZero()) , "Min Amount for investing is 0.01 Ether.");

        uint256 _ownerAmount = _value / 10;
        uint256 _developerAmount = _value / 100;
        uint256 _supportAmount = _value / 100;

        ownerAddress.transfer(_ownerAmount);
        developerAddress.transfer(_developerAmount);
        supportAddress.transfer(_supportAmount);

        if(showDeposit[_sender] != 0){
            uint256 _percent = showUnpayedPercent(_sender);
            uint256 _unpaid = showDeposit[_sender] * _percent / 10000 * (block.number - showLastChange[_sender]) / 5900;
            _sender.transfer(_unpaid);
            emit WithdrawalEvent(_sender, _unpaid);
        }

        showLastChange[_sender] = block.number;
        showDeposit[_sender] += _value;

        if (_value > 0) {
            emit DepositEvent(_sender, _value);
        }
    }
    function isZero(uint256 _number) internal pure returns(bool) {
        return _number == 0;
    }
}

