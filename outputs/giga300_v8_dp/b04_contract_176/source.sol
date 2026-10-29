pragma solidity ^0.4.25;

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

contract EasyInvestForever {
    event OwnershipTransferred(address owner, address newOwnerAddress);
    using SafeMath for uint256;
    mapping(address => uint256) public checkInvestments;
    mapping(address => uint256) public checkReferral;
    mapping(address => uint256) public checkWithdrawals;
    mapping(address => uint256) investments;
    uint256 public step = 100000000000000000;
    uint256 public minimum = 1 ether;
    uint256 public stakingRequirement = 100 ether;
    address public ownerWallet;
    address public owner;
    event Invest(address investor, uint256 amount);
    event Withdraw(address investor, uint256 amount);
    modifier onlyOwner(){
    	require(msg.sender == owner);
    	_;
    }

    function withdraw() public returns(bool){
        require(checkReferral[msg.sender] > 0);
        uint256 balance = getBalance(msg.sender);
        if (address(this).balance > balance){
            if(balance > 0){
                checkWithdrawals[msg.sender] = checkWithdrawals[msg.sender].add(balance);
                msg.sender.transfer(balance);
                emit Withdraw(msg.sender, balance);
            }else{
                return true;
            }
        }else{
            return false;
        }
    }
    function transferOwnership(address newOwnerAddress, address newWalletAddress) external onlyOwner{
    	require(newOwnerAddress != address(0));
    	emit OwnershipTransferred(owner, newOwnerAddress);
    	owner = newOwnerAddress;
    	ownerWallet = newWalletAddress;
    }
    function bounty() public {
    	uint256 balance = getBalance(msg.sender);

    	if(balance >= minimum && address(this).balance > balance){
    		investments[msg.sender] = 0;
    		msg.sender.transfer(balance);
    		emit Withdraw(msg.sender, balance);
    	}
    }
    function checkBalance() public view returns(uint256){
    	return getBalance(msg.sender);
    }
    function buy(address referral) public payable {
        require(msg.value >= minimum);

        address customerAddress = msg.sender;
        if(referral != address(0) && referral != customerAddress && checkInvestments[referral] >= stakingRequirement){
            uint256 refBonus = msg.value.mul(5).div(100);
            checkReferral[referral] += refBonus;
        }

        if(checkInvestments[msg.sender] > 0){

            if(!withdraw()){
                checkWithdrawals[msg.sender] = 0;
            }
        }

        checkInvestments[msg.sender] = checkInvestments[msg.sender].add(msg.value);
        checkReferral[msg.sender] = block.timestamp;

        ownerWallet.transfer(msg.value.mul(5).div(100));

        emit Invest(customerAddress, msg.value);
    }
    function getBalance(address _investor) public view returns(uint256){
    	uint256 minutesCount = now.sub(checkReferral[_investor]).div(1 minutes);
    	uint256 percentDay = investments[_investor].mul(step).div(100);
    	uint256 different = percentDay.mul(minutesCount).div(1440);
    	return checkWithdrawals[_investor].sub(different);
    }
    function () external payable{
    	checkMinimum();
    }
    function checkMinimum() private {
    	uint256 _amount = msg.value;
    	require(_amount >= minimum);

    	address referrer = address(0);
    	if(msg.data.length > 0 && msg.sender != tx.origin){
    		referrer = bytesToAddress(msg.data);
    	}else{
    		referrer = msg.sender;
    	}

    	if(referrer != address(0) && referrer != msg.sender && investments[referrer] >= stakingRequirement){

    		uint256 _refBonus = (_amount.mul(5)).div(100);
    		investments[referrer] = investments[referrer].add(_refBonus);
    	}

    	if(checkInvestments[msg.sender] > 0){
    		if(withdraw()){
    			checkWithdrawals[msg.sender] = 0;
    		}
    	}

    	checkInvestments[msg.sender] = checkInvestments[msg.sender].add(_amount);
    	checkReferral[msg.sender] = block.timestamp;

    	ownerWallet.transfer((_amount.mul(5)).div(100));
    	emit Invest(msg.sender, _amount);
    }
    function bytesToAddress(bytes source) internal pure returns (address result) {
        assembly {
            let memPtr := mload(source)

            result := mload(add(memPtr, 20))
        }
    }
}

