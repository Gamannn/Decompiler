pragma solidity ^0.4.18;

contract BitCoin {
    uint256 public totalSupply;
    uint256 public publicToken;
    uint256 public maxSupply;
    address public contract_owner;
    uint256 public exchangeRate;
    bool public icoOpen;
    mapping (address => FounderLockances) public founderLockance;
    mapping (address => mapping (address => uint256)) public allowance;
    mapping (address => TokenBalance) public balanceOf;
    mapping (address => bool) frozenAccount;
    string public name = "Bit Coin";
    uint8 public decimals = 18;
    string public symbol = "BTC";
    bool private we_are_closed = false;
    struct TokenBalance{
        uint256 value;
    }
    struct FounderLockances{
        uint256 amount;
        uint256 lockTime;
        uint256 releaseTime;
        uint256 releasedAmount;
    }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event FrozenFunds(address target, bool frozen);
    modifier onlyOwner(){
        require(msg.sender == contract_owner);
        _;
    }
    modifier onlyContractOwnerOrAbove(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether);
        _;
    }
    modifier onlyContractOwnerOrAboveForIco(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && !we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForWithdrawal(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawal(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransfer(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowance(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreeze(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreeze(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRate(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIco(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIco(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounder(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisend(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisendAndPublicToken(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisendAndPublicTokenAndMaxSupply(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisendAndPublicTokenAndMaxSupplyAndTotalSupply(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisendAndPublicTokenAndMaxSupplyAndTotalSupplyAndExchangeRate(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisendAndPublicTokenAndMaxSupplyAndTotalSupplyAndExchangeRateAndIcoOpen(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisendAndPublicTokenAndMaxSupplyAndTotalSupplyAndExchangeRateAndIcoOpenAndWeAreClosed(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed);
        _;
    }
    modifier onlyContractOwnerOrAboveForIcoAndWithdrawalAndTransferAndAllowanceAndFreezeAndUnfreezeAndChangeRateAndCloseIcoAndOpenIcoAndUnlockFounderAndMultisendAndPublicTokenAndMaxSupplyAndTotalSupplyAndExchangeRateAndIcoOpenAndWeAreClosedAndPublicTokenIsZero(){
        require(msg.sender == contract_owner || msg.sender.balance >= 1 ether && we_are_closed && publicToken == 0);
        _;
    }

    function () payable public{
        require(icoOpen == true);
        require(msg.value >= 1 finney);
        uint256 tokenToMint = safeDiv(msg.value * exchangeRate , 1 ether);
        require(tokenToMint <= publicToken);
        balanceOf[msg.sender].value += tokenToMint;
        publicToken -= tokenToMint;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256){
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function approve(address _spender, uint256 _value) public returns (bool success){
        require(frozenAccount[msg.sender] == false);
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function founderLockance(address _owner) constant returns (uint256 amount, uint256 lockTime, uint256 releaseTime, uint256 releasedAmount){
        return (founderLockance[_owner].amount, founderLockance[_owner].lockTime, founderLockance[_owner].releaseTime, founderLockance[_owner].releasedAmount);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success){
        uint256 allowanceValue = allowance[_from][msg.sender];
        uint256 senderBalance = balanceOf[_from].value;
        require(senderBalance >= _value && allowanceValue >= _value);
        balanceOf[_to].value += _value;
        balanceOf[_from].value -= _value;
        if(allowanceValue < 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff){
            allowance[_from][msg.sender] -= _value;
        }
        emit Transfer(_from, _to, _value);
        return true;
    }
    function multisend(address[] addresses, uint256 token_amount) public{
        require(founderLockance[msg.sender].amount * token_amount <= founderLockance[msg.sender].releasedAmount);

        for(uint i=0; i<addresses.length; i++){
            _transfer(msg.sender, addresses[i], token_amount);
        }
    }
    function _transfer(address _from, address _to, uint256 _value) internal {

        require(balanceOf[_from].value >= _value);
        if(frozenAccount[_from] != true){
            balanceOf[_from].value -= _value;
            balanceOf[_to].value += _value;
            Transfer(_from, _to, _value);
        }else{
            revert();
        }

    }
    function withdraw() external onlyOwner{
        contract_owner.transfer(this.balance);
    }
    function ownerUnlock(address _owner, uint256 _amount) public onlyOwner{
        require(balanceOf[_owner].value >= _amount);
        balanceOf[_owner].value -= _amount;
        founderLockance[_owner].releasedAmount += _amount;
        totalSupply += _amount;
    }
    function closeIco() public onlyOwner{

        require(icoOpen == true);

        icoOpen = false;
    }
    function balanceOf(address _owner) constant returns (uint256 balance){
        return balanceOf[_owner].value;
    }
    function changeRate(uint256 new_rate) public onlyOwner{
        exchangeRate = new_rate;
    }
    function unfreezeAccount(address target) onlyOwner public{
        frozenAccount[target] = false;
    }
    function openIco() public onlyOwner{
        icoOpen = true;
    }
    function weAreClosed() public onlyOwner{

        founderLockance[contract_owner].amount += publicToken;
        publicToken = 0;
    }
    function transfer(address _to, uint256 _value) returns (bool success){
        require(balanceOf[msg.sender].value >= _value);
        require(frozenAccount[msg.sender] == false);
        balanceOf[msg.sender].value -= _value;
        balanceOf[_to].value += _value;
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function unlockFounder() public{
        uint256 amountToRelease = ((balanceOf[msg.sender].value - founderLockance[msg.sender].releasedAmount) + 1) * founderLockance[msg.sender].amount;
        require(now >= founderLockance[msg.sender].releaseTime);
        require(founderLockance[msg.sender].amount > 0);
        uint256 amountReleased = safeDiv(amountToRelease, founderLockance[msg.sender].amount);
        founderLockance[msg.sender].releasedAmount += amountReleased;
        founderLockance[msg.sender].amount -= amountReleased;
        totalSupply += amountReleased;
        founderLockance[msg.sender].amount -= 1;
        emit UnlockFounder(msg.sender, amountReleased);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining){
        return allowance[_owner][_spender];
    }
    function freezeAccount(address target) onlyOwner public {
        frozenAccount[target] = true;
    }
}

