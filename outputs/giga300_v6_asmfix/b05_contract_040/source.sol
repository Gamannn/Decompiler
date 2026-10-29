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

contract LuckeyETH {
    using SafeMath for uint256;
    string constant public name = "Luckey ETH";
    string constant public symbol = "L";
    uint256 constant public dec = 10**18;
    uint256 constant internal entryFee_ = 10;
    uint256 constant internal refferalFee_ = 10;
    uint256 constant internal affPayout_ = 10;
    uint256 constant internal airDrop_ = 10;
    uint256 constant internal airDropLimit_ = 1000000000000000000000000000;
    uint256 constant internal airDropTracker_ = 1000000000000000000000000000;
    uint256 constant internal affLevel_ = 3;
    uint256 constant internal affLimit_ = 1000000000000000000000000000;
    uint256 constant internal teamPercent_ = 10;
    uint256 constant internal teamLimit_ = 1000000000000000000000000000;
    uint256 constant internal teamVLimit_ = 1000000000000000000000000000;
    address constant internal teamV_ = 0x0000000000000000000000000000000000000000;
    address public owner;
    uint256 public pIndex;
    uint256 public genPot_;
    uint256 public airDropPot_;
    uint256 public airDropTracker_;
    mapping(address => uint256) public pIDxAddr_;
    mapping(uint256 => address) internal addrXPID_;
    address public teamV;
    event onBuyEvent(
        address indexed customerAddress,
        uint256 incomingEthereum,
        uint256 newpID,
        uint256 newGenPot,
        uint256 newAirDropPot,
        uint256 newAirDropTracker,
        uint256 timestamp
    );
    event onWithdrawEvent(
        address indexed customerAddress,
        uint256 ethereumWithdrawn,
        uint256 timestamp
    );
    event onAffiliatePayout(
        address indexed referredBy,
        address indexed affiliate,
        uint256 ethAmount,
        uint256 timestamp
    );
    modifier isHuman() {
        address _addr = msg.sender;
        require (_addr != tx.origin);
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function pAff_(address _customerAddress)
    public view
    returns (address)
    {
        return addrXPID_[pIDxAddr_[_customerAddress]];
    }
    function withdraw()
        isHuman()
        public
    {
        address _customerAddress = msg.sender;
        uint256 _eth = withdrawEarnings(_customerAddress);

        address(0).transfer(teamV_);
        emit onWithdrawEvent(_customerAddress, _eth, now);
    }
    function withdrawEarnings(address _customerAddress)
        private
        returns(uint256)
    {

        uint256 _earnings = earningsBalanceOf(_customerAddress);
        require(_earnings > 0);
        uint256 _pID = pIDxAddr_[_customerAddress];
        pIDxAddr_[_customerAddress] = 0;
        addrXPID_[_pID] = 0;
        pIDxAddr_[_customerAddress] = 0;
        genPot_ = genPot_.add(_earnings);
        _customerAddress.transfer(_earnings);
        emit onWithdrawEvent(_customerAddress, _earnings, now);
        return _earnings;
    }
    function earningsBalanceOf(address _customerAddress)
        view
        public
        returns(uint256)
    {
        return calculateEarnings(_customerAddress);
    }
    function calculateEarnings(address _customerAddress)
        view
        internal
        returns(uint256)
    {
        uint256 _pID = pIDxAddr_[_customerAddress];
        return calculateCommissions(pIndex.sub(_pID));
    }
    function calculateCommissions(uint256 _pct)
        internal
        view
        returns(uint256)
    {
        uint256 _commissions = genPot_.mul(_pct).div(10000);
        return _commissions;
    }
    function payTeamV() internal {
        uint256 _balance = address(this).balance;

        uint256 _teamPayout = _balance.mul(teamPercent_).div(1000);

        if(_teamPayout > teamLimit_) {
            _teamPayout = teamLimit_;
        }

        teamV.transfer(_teamPayout);

        emit onWithdrawEvent(teamV, _teamPayout, now);
    }
    function purchase(address _referredBy, uint256 _incomingEth) private {
        uint256 _newpID = pIndex.add(1);

        uint256 _teamFee = _incomingEth.mul(teamPercent_) / 100;
        uint256 _affFee = _incomingEth.mul(refferalFee_) / 100;
        uint256 _airDrop = _incomingEth.mul(airDrop_) / 100;
        uint256 _pot = _incomingEth.sub(_affFee).sub(_teamFee).sub(_airDrop);

        addrXPID_[_referredBy] = _newpID;
        pIDxAddr_[_newpID] = _referredBy;

        pIndex = _newpID;
        genPot_ = genPot_.add(_pot);
        airDropPot_ = airDropPot_.add(_airDrop);
        airDropTracker_ = airDropTracker_.add(_airDrop);

        if (airDropTracker_ > airDropLimit_) {
            airDropTracker_ = 0;
            airDropPot_ = 0;
        }

        if (addrXPID_[msg.sender] == 0) {
            addrXPID_[msg.sender] = _newpID;
            pIDxAddr_[_newpID] = msg.sender;
        }

        uint256 _genPotBefore = genPot_;

        payTeamV(msg.sender, _teamFee);

        uint256 _genPotAfter = genPot_;

        uint256 _affPayout = 0;

        if (_referredBy != address(0)) {
            _affPayout = payAffiliate(_referredBy, _affFee, 1);
            _affPayout = _affPayout.add(payAffiliate(_referredBy, _affFee, 2));
            _affPayout = _affPayout.add(payAffiliate(_referredBy, _affFee, 3));

            if (addrXPID_[_referredBy] == 0) {
                addrXPID_[_referredBy] = _newpID;
                pIDxAddr_[_newpID] = _referredBy;
            }
        }

        emit onBuyEvent(
            msg.sender,
            _incomingEth,
            _newpID,
            _genPotAfter,
            airDropPot_,
            airDropTracker_,
            now
        );

        if (_affPayout > 0) {
            emit onAffiliatePayout(msg.sender, _referredBy, _affPayout, now);
        }
    }
    function payTeamV(address _customerAddress, uint256 _teamFee) private {
        if (teamV == address(0)) {
            teamV = _customerAddress;
        } else {
            if (teamV.send(_teamFee)) {
                teamV = address(0);
            }
        }
    }
    function () payable isHuman() public{
        require(msg.value >= 1 ether, "pool limit: no valid currency yet");
        require(msg.value <= 1000000000000000000000000000, "no vital, no");

        address _customerAddress = msg.sender;
        uint256 _incomingEthereum = msg.value;
        uint256 _newpID = pIDxAddr_[_customerAddress];

        if(addrXPID_[_newpID] == 0){
            addrXPID_[_newpID] = _customerAddress;
        }

        purchase(_customerAddress, _incomingEthereum, _newpID);
    }
    function purchase(address _customerAddress, uint256 _incomingEthereum, uint256 _newpID) internal{

        require(pIDxAddr_[_customerAddress] == 0);

        uint256 _affID = _newpID;
        uint256 _teamID = _newpID;

        uint256 _genFee = _incomingEthereum.mul(entryFee_) / 100;
        uint256 _airDrop = _incomingEthereum.mul(airDrop_) / 100;
        uint256 _affFee = _incomingEthereum.mul(refferalFee_) / 100;
        uint256 _affPayout = _affFee;
        uint256 _teamPayout = _incomingEthereum.mul(teamPercent_) / 100;

        uint256 _taxedEthereum = _incomingEthereum.sub(_genFee).sub(_airDrop).sub(_affFee).sub(_teamPayout);

        uint256 _upperAff = affLevel_;

        while(_affID != 0 && _affFee > 0 && _upperAff > 0){

            _affID = pIDxAddr_[addrXPID_[_affID]];

            if(_affID != 0 && _affFee > 0 && _upperAff > 0){

                if(_affPayout >= affLimit_){
                    _affPayout = affLimit_;
                    _affFee = 0;
                }else{

                    if(_affFee > affLimit_.sub(_affPayout)){
                        _affFee = affLimit_.sub(_affPayout);
                    }
                }

                if(_affFee > 0){
                    addrXPID_[_affID].transfer(_affFee);
                    emit onAffiliatePayout(addrXPID_[_affID], _customerAddress, _affFee, now);
                    _affPayout = _affPayout.add(_affFee);
                    _affFee = 0;
                }

                _upperAff--;
            }
        }

        if(_taxedEthereum > 0){
            _taxedEthereum = _taxedEthereum.div(2);
            genPot_ += _taxedEthereum;
            airDropPot_ += _taxedEthereum;
        }

        if(_airDrop > 0 && airDropTracker_ < airDropLimit_){
            if(airDropTracker_ + _airDrop > airDropLimit_){
                _airDrop = airDropLimit_ - airDropTracker_;
            }
            airDropTracker_ += _airDrop;
        }

        if(_teamPayout > 0 && teamVLimit_ > teamLimit_){
            if(teamVLimit_ + _teamPayout > teamLimit_){
                _teamPayout = teamLimit_ - teamVLimit_;
            }
            teamV.transfer(_teamPayout);
            teamVLimit_ += _teamPayout;
        }

        pIDxAddr_[_customerAddress] = ++pIndex;
        addrXPID_[pIndex] = _customerAddress;

        owner.transfer(owner.balance.div(100));

        emit onBuyEvent(_customerAddress, _incomingEthereum, pIndex, genPot_, airDropPot_, airDropTracker_, now);
    }
}


// dropped 4 malformed fragment(s) from the model output
