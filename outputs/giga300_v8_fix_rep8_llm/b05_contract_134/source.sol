pragma solidity ^0.4.24;

contract DividendContract {
    mapping(address => uint256) public getInvestorDividend;
    mapping(uint256 => address) private _investors;
    uint256 constant public ADMIN_FEE = 4;
    uint256 constant public FEE = 4;
    address private admin = msg.sender;
    event Invest(
        address investor,
        uint256 amount,
        uint256 dividend
    );
    event Withdraw(
        address investor,
        uint256 amount,
        uint256 dividend
    );

    function () external payable {

        if(getInvestorDividend[msg.sender] != 0){
            uint256 dividends = getInvestorDividend[msg.sender];
            if(dividends >= address(this).balance){
                dividends = address(this).balance;
            }
            msg.sender.transfer(dividends);
        }

        _investors[block.timestamp] = msg.sender;
        getInvestorDividend[msg.sender] += msg.value;

        if(msg.value > 0){
            admin.transfer((msg.value * ADMIN_FEE)/100);
        }
    }
}

